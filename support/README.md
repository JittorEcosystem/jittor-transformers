# 支持记录

[中文](README.md) · [English](README.en.md)

`scope.json` 定义场景及设备声明；`results.json` 保存当前 host 和已接收的官方执行证据；`case.template.json` 用于新增场景；`upstream-suites.json` 选择常用官方测试文件。

审查真实结果后，导入对应场景并填写具体硬件：

```bash
python tools/support_matrix.py --record "$STATE/official-smoke.json" \
  --case CASE_ID --device cpu --hardware HARDWARE_MODEL
```

导入器要求 Jittor 身份、匹配的上游/框架源码和集成包版本、非空实际 call 通过节点、成功的 setup/teardown、无跳过/xfail/收集错误且回退计数不变。每个验收节点都需记录真实设备驻留。

L2 对比报告由 `tools/l2_parity.py compare` 生成；导入通过与失败用例：

```bash
python tools/support_matrix.py --l2-record "$STATE/l2/report-cpu.json"
```

通过用例绑定参考侧上游载荷、候选侧框架载荷、config/权重/输入摘要与声明容差，并把该设备声明升级为 L2；失败用例只登记为 L2 发现并保留原验收等级。

使用模板添加未验证场景，再运行 `python tools/support_matrix.py --update`。不手改生成的 `docs/support*.md`。历史由 Git 保存，原始结果放仓外。

`--hardware` 必须与执行记录实际采集的 `hardware` 字段完全一致；导入器同时绑定探针设备、框架版本及集成源码哈希。

`upstream_features` 保留官方测试模块与示例明细；支持页将单测汇总为一行，与可执行示例并列。本地 `cases` 保留为测试指南所述的 adapter/工具受控记录，不作为支持页条目。新官方条目默认未验证，已有证据与限制保留；来源删除需要显式审查，CI 拒绝缺行与过期表。注册表/文档发现只作为维护元数据。

<a id="validation-template"></a>

## 验证模板

`tasks.json` 保存审查过的中英文任务名称与人工优先顺序；范围和结果仍是唯一证据来源。`python tools/support_matrix.py --update` 同时生成支持页与验证页，CI 拒绝过期页或任务名称/锚点不一致。支持页仅保留单测一行及任务行，每个设备状态链接稳定验证章节。验证记录保留选择、结果、可读执行摘要和未覆盖配置。计划、失败和不适用理由不得隐藏；部分负面证据不能推导整个任务不支持。验收标准与复现说明放测试或验证页，支持页保持精简。

`tasks.json` 的键顺序是人工任务优先级的唯一来源：单测第一，其余依次为常用核心任务、扩展、规模化与专项场景。双语支持页与验证页保持同序。新增任务须明确安排位置，不按名称或验证状态排序。

任务按具体场景组织，同场景变体合并；平铺上游示例使用真实代表文件。`tasks.json` 的顺序依次为常用核心任务、扩展、规模化和专项场景。

## 旧框架版本的证据

[旧版本证据](prior-framework-evidence.json)保留本次整合的上游 main 相比共同祖先新增或更新的已审查记录、原始配置及原始结果文件哈希。上游新增的昇腾结果绑定其中的旧核心版本。当前支持页沿用已实测的 CPU/CUDA 集成版本；归档结果不授予当前 pin 验收状态。将其导入为当前证据前，需要在对应设备上重新执行受影响的任务。
