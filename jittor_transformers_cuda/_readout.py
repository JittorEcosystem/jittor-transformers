"""First-order training with a frozen CUDA readout and dynamic input dimensions."""


def readout_gradient(gradient, weight, torch, *, grouped_bmm=None):
    batch, length, vocab = gradient.shape
    # A strided, per-example forward uses a shared weight across the batch.
    # Preserve the same row grouping in its input gradient. Expanding the
    # weight creates a zero-stride view, not a copy for each example.
    if grouped_bmm is not None:
        # The CUDA batched operator can consume a zero batch stride on 4-D
        # matrices, whereas the 3-D wrapper materializes expanded weights.
        matrix = gradient.contiguous().reshape(1, batch, length, vocab)
        right = weight.reshape(1, 1, vocab, -1).expand(1, batch, vocab, weight.shape[-1])
    else:
        matrix = gradient.reshape(1, batch * length, vocab).contiguous()
        right = weight.unsqueeze(0)
    matrix.sync()
    result = (torch.bmm if grouped_bmm is None else grouped_bmm)(matrix, right)
    result.sync()
    return result.reshape(batch, length, weight.shape[-1])


def batch_view(x, weight):
    """A row-packed slice with a gap between consecutive examples."""
    b,n,d=x.shape
    if b<=1 or x.is_contiguous() or b*weight.numel()>=2**31:
        return False
    stride=x.stride()
    return stride[0]>n*d and stride[1]==d and stride[2]==1


def project_rows(x, weight, jt):
    """One shared frozen projection over the packed batch and token axes."""
    batch, length, width = x.shape
    rows = x.reshape(1, batch * length, width)
    matrix = weight.reshape(1, weight.shape[0], width)
    return jt.nn.bmm_transpose(rows, matrix).reshape(batch, length, weight.shape[0])


def project_batch(x,weight,jt):
    b,n,d=x.shape
    v=weight.shape[0]
    matrices=weight.reshape(1,1,v,d).expand(1,b,v,d)
    return jt.nn.bmm_transpose(x.reshape(1,b,n,d),matrices).reshape(b,n,v)


def operation(torch, batched=None, *, grouped_counts=None, grouped_bmm=None):
    class Frozen(torch.autograd.Function):
        @staticmethod
        def forward(ctx, x, weight):
            ctx.save_for_backward(weight)
            if batched is not None:
                return batched(x,weight)
            return torch.nn.functional.linear(x.reshape(-1, x.shape[-1]), weight).reshape(*x.shape[:-1], -1)

        @staticmethod
        def backward(ctx, gradient):
            weight, = ctx.saved_tensors
            result = readout_gradient(gradient, weight, torch, grouped_bmm=grouped_bmm)
            if grouped_counts is not None:
                grouped_counts["batch_backward"] = grouped_counts.get("batch_backward", 0) + 1
            return result, None
    return Frozen.apply
