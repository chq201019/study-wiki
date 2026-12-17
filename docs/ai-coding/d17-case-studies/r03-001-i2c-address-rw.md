---
title: "I2C 7 位地址与读写位校验主机模型"
description: "主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d17", "round/r03", "实测案例库", "新写", "实测案例", "host-model"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "i2c-address-rw · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: i2c-address-rw
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel I2C 子系统文档 · https://docs.kernel.org/i2c/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 7 位地址与读写位校验主机模型

把「I2C 7 位地址与读写位校验主机模型」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：命令 `python3 test_impl.py`；diff +1/-1 行（hunks=1），涉及文件 21 行；验收以 `python3 test_impl.py` 与「修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑」为准（核验日期 2026-12-16，记录 D17-new-001）。

## 对象、参数与验收锚点（D17-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | I2C / 协议校验（I2C 7 位地址与读写位校验主机模型） · 记录 D17-new-001 |
| 主题焦点 | 主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-001 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +1/-1 行（hunks=1），涉及文件 21 行 · 记录 D17-new-001 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-001 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-001 |
| 验收指标 | 修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-001 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-001 |

## 场景拆解与适用边界（D17-new-001）

在标识 i2c-address-rw 的 R03 记录中，我们围绕「I2C 7 位地址与读写位校验主机模型」给出一条可复跑路径：先固定 I2C / 协议校验（I2C 7 位地址与读写位校验主机模型） 的版本，再把 主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令、diff、测试… 拆成最小步骤，最后用证据表判断通过还是驳回。

团队复用时，把 i2c-address-rw 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与 rw=2…、把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据 与成本口径 输入估算 28 token、输出估算 16 token，按示例单价折算 $2.8e-05（估算口径见页内），避免同类问题在 I2C / 协议校验（I2C 7 位地址与读写位校验主机模型） 上重复出现。

场景补充（i2c-address-rw）：对象为 I2C / 协议校验（I2C 7 位地址与读写位校验主机模型），当前核验的版本与日期是 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 输入估算 28 token、输出估算 16 token，按示例单价折算 $2.8e-05（估算口径见页内） 记录，超过上限先缩小任务或压缩上下文（记录 D17-new-001）。

## 方法要点（8 条）（D17-new-001）

1. **目标与边界。** 处理「I2C 7 位地址与读写位校验主机模型」时先把「主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令…」的完成定义写清：修复前失败可复现、修复后 5/5 测试通过且命令 `python3 test_impl.py` 可重跑；范围之外的优化另开任务并保留基线。 在 I2C / 协议校验（I2C 7 位地址与读写位校验主机模型） 上执行前先固定版本与基线：命令 `python3 test_impl.py`；diff +1/-1 行（hunks=1），涉及文件 21 行，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D17-new-001）。 对于 D17-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D17-new-001）。
2. **输入与上下文。** 为「I2C 7 位地址与读写位校验主机模型」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 作为核对字段与反例来源。 与本页无关的内容如 整份编译日志、历史会话寒暄与与案例无关的仓库文件 应裁剪或摘要成带路径的索引；长材料只保留与「主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令…」直接相关的片段。 本页记录 D17-new-001 要求把「I2C 7 位地址与读写位校验主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 命令 `python3 test_impl.py`；diff +1/-1 行（hunks=1），涉及文件 21 行；涉及寄存器或配置字段时按 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @… 逐项核对复位值、写值、只读/写 1 清除属性与副作用。 涉及 I2C / 协议校验（I2C 7 位地址与读写位校验主机模型） 的运行环境与版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准。 围绕 D17-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
4. **执行与步骤。** 落地「I2C 7 位地址与读写位校验主机模型」时先运行 `python3 test_impl.py` 记录当前状态，再按单变量原则修改；每次修改后用 `python3 test_impl.py` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「I2C 7 位地址与读写位校验主机模型」的结果。 对于 D17-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D17-new-001）。
5. **验证与证据。** 验证侧以 `python3 test_impl.py` 为主命令，记录 修复后 5/5 通过，耗时合计 46.5 ms，diff +1/-1 行，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场。 复验时对照 修复后 5/5 通过，耗时合计 46.5 ms，diff +1/-1 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。 本页记录 D17-new-001 要求把「I2C 7 位地址与读写位校验主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与 rw=2 两个边界用例失败。 与 把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D17-new-001）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令…」补一条回归用例（记录 D17-new-001）。 本页记录 D17-new-001 要求把「I2C 7 位地址与读写位校验主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D17-new-001）。 本页记录 D17-new-001 要求把「I2C 7 位地址与读写位校验主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「I2C 7 位地址与读写位校验主机模型」的适用边界、主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书、环境、命令… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `python3 test_impl.py` 与关键样例，对比 修复后 5/5 通过，耗时合计 46.5 ms，diff +1/-1 行 是否退化，再决定是否迁移并更新来源日期（记录 D17-new-001）。 本页记录 D17-new-001 要求把「I2C 7 位地址与读写位校验主机模型」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 实测记录与可复现数据（D17-new-001）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | I2C 7 位地址与读写位校验主机模型；I2C / 协议校验；失败：首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与 rw=2 两个边界用例失败。 记录 D17-new-001 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-001） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-001） |
| 关键 diff 与改动行数 | 新增 1 行、删除 1 行（hunks=1）；变更前 2 行→变更后 2 行；涉及源码/测试合计 21 行（记录 D17-new-001） |
| 测试/编译结果 | 修复前 3/5 通过（rc=1）；修复后 5/5 通过（rc=0）；输出尾行：PASS 5/5（记录 D17-new-001） |
| 耗时（墙钟） | 修复前运行 23.55 ms；修复后运行 22.95 ms；合计 46.5 ms（本机实测，记录 D17-new-001） |
| Token/费用口径 | 输入估算 28 token、输出估算 16 token，按示例单价折算 $2.8e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-001） |
| 失败与修复过程 | 失败：首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与 rw=2 两个边界用例失败。 修复：把地址范围改为 0x00–0x7F，并显式限制 rw 仅可取 0 或 1 后 5/5 通过。（记录 D17-new-001） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-001） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r03_cases/i2c-address-rw`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-001） |

### 修复前失败输出与关键 diff（D17-new-001）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=[60, 0] expected=True got=True / PASS T02 args=[119, 1] expected=True got=True / FAIL T03 args=[128, 0] expected=False got=True / FAIL T04 args=[60, 2] expected=False got=True
# 修复后退出码 rc=0；输出尾行：
PASS T03 args=[128, 0] expected=False got=False / PASS T04 args=[60, 2] expected=False got=False / PASS T05 args=[-1, 0] expected=False got=False / PASS 5/5
```

```diff
--- before

+++ after

@@ -1,2 +1,2 @@

 def run(addr, rw):
-    return 0 <= addr <= 0x80
+    return 0 <= addr <= 0x7F and rw in (0, 1)
```

## 风险与证据矩阵（D17-new-001）

| 检查维度 | 「I2C 7 位地址与读写位校验主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-001） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-001） |
| 风险样例 | 是否覆盖 首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与… | 反例、日志或测试用例 | 记录 D17-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-001 |

## 常见误区（D17-new-001）

1. **误区（D17-new-001）：** 在「I2C 7 位地址与读写位校验主机模型」中把「主机模型实测案例 i2c-address-rw：I2C / 协议校验；任务书…」当成口号，没有写成可执行验收标准（D17-new-001）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过 修复前失败可复现、修复后 5/5 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-001）：** 处理「I2C 7 位地址与读写位校验主机模型」时忽略 首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与… 的触发条件，只按顺利路径测试（D17-new-001）；**纠正：** 为 D17-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-001）：** 撰写「I2C 7 位地址与读写位校验主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D17-new-001）；**纠正：** 回到 D17-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D17-new-001）：** 推进「I2C 7 位地址与读写位校验主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-001）；**纠正：** 对 D17-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-001）：** 交付「I2C 7 位地址与读写位校验主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-001）；**纠正：** 为 D17-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-new-001）

- [ ] 已写明「I2C 7 位地址与读写位校验主机模型」的范围、禁止项与完成定义（D17-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D17-new-001）
- [ ] 已确认关键参数 命令 `python3 test_impl.py`；diff +1/-1 行… 与 I2C / 协议校验（I2C 7 位地址与读写位校验主机模型） 实际版本一致（D17-new-001）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-001）
- [ ] 已为 首版把合法地址上限写成 0x80 且未校验 rw 位，0x80 与… 准备失败注入或反例检查（D17-new-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D17-new-001）

## 关联阅读（D17-new-001）

- R03 配套深化页：[r03-deepen-001-i2c-addr-mutation.md](r03-deepen-001-i2c-addr-mutation.md)
- R03 原位补强原页：[r02-001-esp32-gpio-debounce.md](r02-001-esp32-gpio-debounce.md)
- 同模块关联：[r03-008-uart-frame-state.md](r03-008-uart-frame-state.md)
- 跨模块阅读 D20：[r03-001-revision-log.md](../d20-maintenance-antipatterns/r03-001-revision-log.md)（记录 D17-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-new-001）

## 资料来源（D17-new-001）

以下来源用于「I2C 7 位地址与读写位校验主机模型」口径核对（记录 D17-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）
- Linux Kernel I2C 子系统文档：[https://docs.kernel.org/i2c/index.html](https://docs.kernel.org/i2c/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-001）
