---
title: "CAN 经典帧与 FD DLC 长度映射主机模型"
description: "主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "can-dlc-len · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: can-dlc-len
sources:
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CAN 经典帧与 FD DLC 长度映射主机模型

面对「CAN 经典帧与 FD DLC 长度映射主机模型」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试、耗时…」展开。本页锚点：命令 `python3 test_impl.py`；diff +4/-1 行（hunks=2），涉及文件 24 行；验收以 `python3 test_impl.py` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」为准（核验日期 2026-12-16，记录 D17-new-011）。

## 对象、参数与验收锚点（D17-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CAN / 帧长度（CAN 经典帧与 FD DLC 长度映射主机模型） · 记录 D17-new-011 |
| 主题焦点 | 主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-011 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +4/-1 行（hunks=2），涉及文件 24 行 · 记录 D17-new-011 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-011 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-011 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-011 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-011 |

## 场景拆解与适用边界（D17-new-011）

在标识 can-dlc-len 的记录中，我们围绕「CAN 经典帧与 FD DLC 长度映射主机模型」给出一条可复跑路径：先固定 CAN / 帧长度（CAN 经典帧与 FD DLC 长度映射主机模型） 的版本，再把主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试、耗时… 拆成最小步骤，最后用证据表判断通过还是驳回。

若要把本页 can-dlc-len 迁移到新芯片、新 SDK 或新工具版本，先重跑 python3 test_impl.py 与关键边界样例，确认统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成 9–15 字节而不是 12… 与把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据的检查仍然有效，再更新来源日期与适用版本（记录 D17-new-011）。

记录 D17-new-011 的复核提示：把 CAN 规范（ISO 11898） 的章节号、本地命令输出与失败样本放在同一证据目录；涉及主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试、耗时… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 can-dlc-len。

## 方法要点（8 条）（D17-new-011）

1. **目标与边界。** 「CAN 经典帧与 FD DLC 长度映射主机模型」的目标不是堆叠术语，而是把「主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试…」变成可复跑的动作、参数与证据，默认只改允许目录。在 CAN / 帧长度（CAN 经典帧与 FD DLC 长度映射主机模型） 上执行前先固定版本与基线：命令 `python3 test_impl.py`；diff +4/-1 行（hunks=2），涉及文件 24 行，并在任务卡写明退出条件、责任人、证据位置与回滚方式。对于 D17-new-011，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D17-new-011）。
2. **输入与上下文。** 输入先准备 CAN 规范（ISO 11898） 的版本/章节/访问记录，以及环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如整份编译日志、历史会话寒暄与与案例无关的仓库文件应裁剪或摘要成带路径的索引；长材料只保留与「主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试…」直接相关的片段。在 D17-new-011 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-011）。
3. **事实与参数。** 关键事实以命令 `python3 test_impl.py`；diff +4/-1 行（hunks=2），涉及文件 24 行为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误。涉及 CAN / 帧长度（CAN 经典帧与 FD DLC 长度映射主机模型） 的运行环境与版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。在 D17-new-011 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D17-new-011）。
4. **执行与步骤。** 落地「CAN 经典帧与 FD DLC 长度映射主机模型」时先运行 `python3 test_impl.py` 记录当前状态，再按单变量原则修改；每次修改后用 `python3 test_impl.py` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D17-new-011）。本页记录 D17-new-011 要求把「CAN 经典帧与 FD DLC 长度映射主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「CAN 经典帧与 FD DLC 长度映射主机模型」的验收要把修复前 1/5 通过（rc=1），修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入命令输出、diff 摘要、修复前后测试计数与耗时 57.76 ms。复验时对照修复后 5/5 通过，耗时合计 57.76 ms，diff +4/-1 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。本页记录 D17-new-011 要求把「CAN 经典帧与 FD DLC 长度映射主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「CAN 经典帧与 FD DLC 长度映射主机模型」中最容易踩的坑是统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成 9–15 字节而不是 12/16/20/24/32…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 CAN 规范（ISO 11898） 对照版本，再运行 `python3 test_impl.py` 或人工复核。围绕 D17-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D17-new-011）。本页记录 D17-new-011 要求把「CAN 经典帧与 FD DLC 长度映射主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「CAN 经典帧与 FD DLC 长度映射主机模型」的适用边界、主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令、diff、测试…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。对于 D17-new-011，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D17-new-011）。

## 实测记录与可复现数据（D17-new-011）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | CAN 经典帧与 FD DLC 长度映射主机模型；CAN / 帧长度；失败：统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成 9–15 字节而不是 12/16/20/24/32/48/64，5 项中 3 项失败。记录 D17-new-011 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-011） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-011） |
| 关键 diff 与改动行数 | 新增 4 行、删除 1 行（hunks=2）；变更前 2 行→变更后 5 行；涉及源码/测试合计 24 行（记录 D17-new-011） |
| 测试/编译结果 | 修复前 1/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-new-011） |
| 耗时（墙钟） | 修复前运行 25.62 ms；修复后运行 32.14 ms；合计 57.76 ms（本机实测，记录 D17-new-011） |
| Token/费用口径 | 输入估算 27 token、输出估算 47 token，按示例单价折算 \$6.4e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-011） |
| 失败与修复过程 | 失败：统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成 9–15 字节而不是 12/16/20/24/32/48/64，5 项中 3 项失败。修复：区分经典帧上限 8 字节与 FD 映射表 [0..8,12,16,20,24,32,48,64] 并拒绝越界 DLC 后 5/5 通过。（记录 D17-new-011） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-011） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/can-dlc-len`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-011） |

### 修复前失败输出与关键 diff（D17-new-011）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=[8, False] expected=8 got=8 / FAIL T02 args=[9, False] expected=-1 got=9 / FAIL T03 args=[9, True] expected=12 got=9 / FAIL T04 args=[15, True] expected=64 got=15
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=[9, True] expected=12 got=12 / PASS T04 args=[15, True] expected=64 got=64 / PASS T05 args=[15, False] expected=-1 got=-1 / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,2 +1,5 @@

+FD_MAP = [0, 1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 20, 24, 32, 48, 64]
 def run(dlc, fd=False):
-    return dlc
+    if not (0 <= dlc <= (15 if fd else 8)):
+        return -1
+    return FD_MAP[dlc] if fd else dlc
```

## 风险与证据矩阵（D17-new-011）

| 检查维度 | 「CAN 经典帧与 FD DLC 长度映射主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-011） |
| 事实来源 | 是否标注 CAN 规范（ISO 11898） 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-011） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-011） |
| 风险样例 | 是否覆盖统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成… | 反例、日志或测试用例 | 记录 D17-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-011 |

## 常见误区（D17-new-011）

1. **误区（D17-new-011）：** 在「CAN 经典帧与 FD DLC 长度映射主机模型」中把「主机模型实测案例 can-dlc-len：CAN / 帧长度；任务书、环境、命令…」当成口号，没有写成可执行验收标准（D17-new-011）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-011）：** 处理「CAN 经典帧与 FD DLC 长度映射主机模型」时忽略统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成… 的触发条件，只按顺利路径测试（D17-new-011）；**纠正：** 为 D17-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-011）：** 撰写「CAN 经典帧与 FD DLC 长度映射主机模型」时引用未标版本的二手资料或模型自造参数，替代 CAN 规范（ISO 11898）（D17-new-011）；**纠正：** 回到 D17-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-new-011）：** 推进「CAN 经典帧与 FD DLC 长度映射主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-011）；**纠正：** 对 D17-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-011）：** 交付「CAN 经典帧与 FD DLC 长度映射主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-011）；**纠正：** 为 D17-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-new-011）

- [ ] 已写明「CAN 经典帧与 FD DLC 长度映射主机模型」的范围、禁止项与完成定义（D17-new-011）
- [ ] 已核对 CAN 规范（ISO 11898） 的版本/章节并记录核验日期 2026-12-16（D17-new-011）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +4/-1 行… 与 CAN / 帧长度（CAN 经典帧与 FD DLC 长度映射主机模型… 实际版本一致（D17-new-011）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-011）
- [ ] 已为统一按 dlc 当字节数处理，FD 的 DLC=9–15 被算成… 准备失败注入或反例检查（D17-new-011）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-011）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-011）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-011）

## 关联阅读（D17-new-011）

- 配套深化页：[r03-deepen-008-can-dlc-fd.md](r03-deepen-008-can-dlc-fd.md)
- 同模块关联：[r03-004-spi-flash-jedec.md](r03-004-spi-flash-jedec.md)
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-new-011）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-new-011）

## 资料来源（D17-new-011）

以下来源用于「CAN 经典帧与 FD DLC 长度映射主机模型」口径核对（记录 D17-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）
- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-011）

---

**上一篇**：[CAN 标识符掩码过滤器匹配主机模型](./r03-010-can-filter-mask.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CAN 错误计数 TEC/REC 状态迁移主机模型](./r03-012-can-tec-rec.md)
