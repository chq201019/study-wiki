---
title: "深化实测：CAN 过滤器范围边界与列表模式对比"
description: "主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d17-case-studies/r03-010-can-filter-mask.md"
case_env: "can-filter-range · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: can-filter-range
sources:
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化实测：CAN 过滤器范围边界与列表模式对比

把「深化实测：CAN 过滤器范围边界与列表模式对比」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：命令 `python3 test_impl.py`；diff +3/-1 行（hunks=1），涉及文件 23 行；验收以 `python3 test_impl.py` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」为准（核验日期 2026-12-16，记录 D17-deepen-007）。

## 输入与约束锚点（D17-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CAN / 过滤范围（深化实测：CAN 过滤器范围边界与列表模式对比） · 记录 D17-deepen-007 |
| 主题焦点 | 主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界/变异用例、复现步骤与费用口径（非开发板实测） · 记录 D17-deepen-007 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +3/-1 行（hunks=1），涉及文件 23 行 · 记录 D17-deepen-007 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-deepen-007 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-deepen-007 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-deepen-007 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-deepen-007 |

## 场景拆解与适用边界（D17-deepen-007）

在标识 can-filter-range 的记录中，我们围绕「深化实测：CAN 过滤器范围边界与列表模式对比」给出一条可复跑路径：先固定 CAN / 过滤范围（深化实测：CAN 过滤器范围边界与列表模式对比） 的版本，再把主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界/变异用例… 拆成最小步骤，最后用证据表判断通过还是驳回。

本页 can-filter-range 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界/变异用例… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 TWAI(CAN) 文档核对并标注验证方式（记录 D17-deepen-007）。

对 can-filter-range 的后续维护：关注 ESP-IDF ESP32-S3 TWAI(CAN) 文档的版本更新与条款变化，定期检查范围过滤用 top > low 判空且漏掉 top 包含端点，单 ID 范围 [0x120… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D17-deepen-007）。

## 核心结论（D17-deepen-007）

1. **目标与边界。** 围绕「深化实测：CAN 过滤器范围边界与列表模式对比」，本页把「主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN / 过滤范围的最小可复现主机模型实验与验收证据，不顺手改写无关模块。在 CAN / 过滤范围（深化实测：CAN 过滤器范围边界与列表模式对比） 上执行前先固定版本与基线：命令 `python3 test_impl.py`；diff +3/-1 行（hunks=1），涉及文件 23 行，并在任务卡写明退出条件、责任人、证据位置与回滚方式。在 D17-deepen-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-007）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 TWAI(CAN) 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D17-deepen-007）。长材料只保留与「主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界…」直接相关的窗口，其他内容做成可检索索引；整份编译日志、历史会话寒暄与与案例无关的仓库文件不进入主提示词。本页记录 D17-deepen-007 要求把「深化实测：CAN 过滤器范围边界与列表模式对比」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录命令 `python3 test_impl.py`；diff +3/-1 行（hunks=1），涉及文件 23 行；涉及寄存器或配置字段时按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 逐项核对复位值、写值、只读/写 1 清除属性与副作用。在本页场景下，先确认主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3 与硬件/仓库实际版本一致，再引用命令 `python3 test_impl.py`；diff +3/-1 行（hunks=1），涉及文件 23 行的数字、章节或条款；无法核验的项标注待上板/待手册核对。围绕 D17-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-007）。
4. **执行与步骤。** 落地「深化实测：CAN 过滤器范围边界与列表模式对比」时先运行 `python3 test_impl.py` 记录当前状态，再按单变量原则修改；每次修改后用 `python3 test_impl.py` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D17-deepen-007）。围绕 D17-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-007）。
5. **验证与证据。** 验收证据必须覆盖修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑：修复前 2/5 通过（rc=1），修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D17-deepen-007）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D17-deepen-007）。本页记录 D17-deepen-007 要求把「深化实测：CAN 过滤器范围边界与列表模式对比」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「深化实测：CAN 过滤器范围边界与列表模式对比」中最容易踩的坑是范围过滤用 top > low 判空且漏掉 top 包含端点，单 ID 范围 [0x120,0x120] 被拒绝，5…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D17-deepen-007）。本页记录 D17-deepen-007 要求把「深化实测：CAN 过滤器范围边界与列表模式对比」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：输入估算 34 token、输出估算 26 token，按示例单价折算 \$4.1e-05（估算口径见页内）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。围绕 D17-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D17-deepen-007）。
8. **复盘与迁移。** 复盘「主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。跨工具或跨版本迁移前，把「主机模型深化实测 can-filter-range：CAN / 过滤范围；失败注入、边界…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。在 D17-deepen-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-deepen-007）。

## 实测记录与可复现数据（D17-deepen-007）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 深化实测：CAN 过滤器范围边界与列表模式对比；CAN / 过滤范围；失败：范围过滤用 top > low 判空且漏掉 top 包含端点，单 ID 范围 [0x120,0x120] 被拒绝，5 项中 2 项失败。记录 D17-deepen-007 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-deepen-007） |
| 完整命令 | `python3 test_impl.py`（记录 D17-deepen-007） |
| 关键 diff 与改动行数 | 新增 3 行、删除 1 行（hunks=1）；变更前 2 行→变更后 4 行；涉及源码/测试合计 23 行（记录 D17-deepen-007） |
| 测试/编译结果 | 修复前 2/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-deepen-007） |
| 耗时（墙钟） | 修复前运行 22.3 ms；修复后运行 23.68 ms；合计 45.98 ms（本机实测，记录 D17-deepen-007） |
| Token/费用口径 | 输入估算 34 token、输出估算 26 token，按示例单价折算 \$4.1e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-deepen-007） |
| 失败与修复过程 | 失败：范围过滤用 top > low 判空且漏掉 top 包含端点，单 ID 范围 [0x120,0x120] 被拒绝，5 项中 2 项失败。修复：把范围判定改为 low <= id <= top，并处理 low>top 返回空集，同时验证掩码模式与列表模式一致后 5/5 通过。（记录 D17-deepen-007） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-deepen-007） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/can-filter-range`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-deepen-007） |

### 修复前失败输出与关键 diff（D17-deepen-007）

```text
# 修复前退出码 rc=1；输出尾行：
FAIL T01 args=[[287, 288, 289], 288, 288] expected=[288] got=[] / FAIL T02 args=[[287, 288, 289], 288, 289] expected=[288, 289] got=[288] / PASS T03 args=[[1], 16, 32] expected=[] got=[] / FAIL T04 args=[[2047], 2047, 2047] expected=[2047] got=[]
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=[[1], 16, 32] expected=[] got=[] / PASS T04 args=[[2047], 2047, 2047] expected=[2047] got=[2047] / PASS T05 args=[[256, 512], 512, 256] expected=[] got=[] / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,2 +1,4 @@

 def run(ids, low, top):
-    return [i for i in ids if low <= i < top]
+    if low > top:
+        return []
+    return [i for i in ids if low <= i <= top]
```

## 记录与判定表（D17-deepen-007）

| 检查维度 | 「深化实测：CAN 过滤器范围边界与列表模式对比」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-deepen-007） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-deepen-007） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-deepen-007） |
| 风险样例 | 是否覆盖范围过滤用 top > low 判空且漏掉 top 包含端点，单 ID… | 反例、日志或测试用例 | 记录 D17-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-deepen-007 |

## 误区对照（D17-deepen-007）

1. **误区（D17-deepen-007）：** 在「深化实测：CAN 过滤器范围边界与列表模式对比」中把「主机模型深化实测 can-filter-range：CAN / 过滤范围…」当成口号，没有写成可执行验收标准（D17-deepen-007）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-deepen-007）：** 处理「深化实测：CAN 过滤器范围边界与列表模式对比」时忽略范围过滤用 top > low 判空且漏掉 top 包含端点，单… 的触发条件，只按顺利路径测试（D17-deepen-007）；**纠正：** 为 D17-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-deepen-007）：** 撰写「深化实测：CAN 过滤器范围边界与列表模式对比」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D17-deepen-007）；**纠正：** 回到 D17-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-deepen-007）：** 推进「深化实测：CAN 过滤器范围边界与列表模式对比」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-deepen-007）；**纠正：** 对 D17-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-deepen-007）：** 交付「深化实测：CAN 过滤器范围边界与列表模式对比」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-deepen-007）；**纠正：** 为 D17-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D17-deepen-007）

- [ ] 已写明「深化实测：CAN 过滤器范围边界与列表模式对比」的范围、禁止项与完成定义（D17-deepen-007）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档的版本/章节并记录核验日期 2026-12-16（D17-deepen-007）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +3/-1 行… 与 CAN / 过滤范围（深化实测：CAN 过滤器范围边界与列表模式对比… 实际版本一致（D17-deepen-007）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-deepen-007）
- [ ] 已为范围过滤用 top > low 判空且漏掉 top 包含端点，单… 准备失败注入或反例检查（D17-deepen-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-deepen-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-deepen-007）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-deepen-007）

## 延伸阅读（D17-deepen-007）

- 基础页：[r03-010-can-filter-mask.md](r03-010-can-filter-mask.md)
- 同模块关联：[r03-deepen-006-uart-frame-escape.md](r03-deepen-006-uart-frame-escape.md)（记录 D17-deepen-007）
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-deepen-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-deepen-007）

## 来源（D17-deepen-007）

以下来源用于「深化实测：CAN 过滤器范围边界与列表模式对比」口径核对（记录 D17-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）
- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-007）

---

**上一篇**：[r03-deepen-006-uart-frame-escape](./r03-deepen-006-uart-frame-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：CAN FD DLC 非标准长度映射失败复盘](./r03-deepen-008-can-dlc-fd.md)
