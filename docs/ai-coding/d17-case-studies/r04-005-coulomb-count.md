---
title: "库仑计数充放电积分与符号校验主机模型"
description: "主机模型实测案例 coulomb-count：电池 / 电量计；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "bms-gauge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "coulomb-count · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: coulomb-count
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 库仑计数充放电积分与符号校验主机模型

把「库仑计数充放电积分与符号校验主机模型」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D17-new-005：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 场景锚点与输入事实：库仑计数充放电积分与符号校验主机模型（D17-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 电池 / 电量计（库仑计数充放电积分与符号校验主机模型） · 记录 D17-new-005 |
| 主题焦点 | 主机模型实测案例 coulomb-count：电池 / 电量计；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-005 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行 · 记录 D17-new-005 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-005 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-005 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-005 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-005 |

## 具体事实（10 项）（D17-new-005）

- **事实 1：** 实测对象：coulomb-count「库仑计数充放电积分与符号校验主机模型」，领域电池 / 电量计，记录 D17-new-005
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「库仑计数充放电积分与符号校验主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `coulomb-count` 目录运行
- **事实 4：** diff 事实：+10/-1 行（hunks=1），涉及源码/测试共 30 行（补充：见「库仑计数充放电积分与符号校验主机模型」）
- **事实 5：** 测试事实：修复前 3/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「库仑计数充放电积分与符号校验主机模型」）
- **事实 6：** 耗时事实：修复前 34.05 ms，修复后 35.37 ms，合计 69.42 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 36 token、输出估算 87 token，折算 \$0.000115（示例单价口径）
- **事实 8：** 缺陷与修复：首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。修复：保留电流符号按 µAh 整数四舍五入积分，校验容量、时间与电流范围。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「库仑计数充放电积分与符号校验主机模型」）
- **事实 10：** 来源与复现：nRF52840 产品规格书等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/coulomb-count`，核验日期 2026-12-16

## 场景拆解与适用边界：库仑计数充放电积分与符号校验主机模型（D17-new-005）

「库仑计数充放电积分与符号校验主机模型」的讨论对象是电池 / 电量计（库仑计数充放电积分与符号校验主机模型），验收锚点为 `python3 test_impl.py`；本文把操作顺序、事实来源与反例放在同一页便于复核。

实施时先记录基线：运行 python3 test_impl.py 保存退出码、输出摘要与时间；再按单变量原则处理主机模型实测案例 coulomb-count：电池 / 电量计；任务书、环境、命令、diff…。若出现首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。，停止叠加补丁，回到最小复现并对照官方来源修正（coulomb-count）。

场景补充（coulomb-count）：对象为电池 / 电量计（库仑计数充放电积分与符号校验主机模型），当前核验版本与日期是主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。执行时只开放必要目录与工具，敏感数据先脱敏，预算按输入估算 36 token、输出估算 87 token，按示例单价折算 \$0.000115（估算口径见页内） 记录（D17-new-005）。

## 关键要点（8 条）（D17-new-005）

1. **范围与完成定义。** 把「库仑计数充放电积分与符号校验主机模型」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D17-new-005 的对象为电池 / 电量计（库仑计数充放电积分与符号校验主机模型），范围为电池 / 电量计的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 整理「库仑计数充放电积分与符号校验主机模型」输入时区分常驻规则、任务输入与按需证据三层：常驻层放环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU…，按需层只给与命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行相关的片段，整份编译日志、历史会话寒暄与与案例无关的仓库文件全部排除。本页输入标识 coulomb-count，来源锚点 nRF52840 产品规格书，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行；寄存器/配置项按环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 逐位确认复位值、只读属性与写 1 清除语义。核验口径 D17-new-005：参数命令 `python3 test_impl.py`；diff +10/-1 行（hunks=1），源码与测试合计 30 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 用 `python3 test_impl.py` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `python3 test_impl.py` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「库仑计数充放电积分与符号校验主机模型」）。步骤记录 D17-new-005：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 「库仑计数充放电积分与符号校验主机模型」的通过标准不是“能跑”，而是修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D17-new-005）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 69.42 ms。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。做一次故障注入，确认失败可复现且修复真实生效（补充：见「库仑计数充放电积分与符号校验主机模型」）。反例记录（D17-new-005）：首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「库仑计数充放电积分与符号校验主机模型」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「库仑计数充放电积分与符号校验主机模型」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D17-new-005）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 36 token、输出估算 87 token，按示例单价折算 \$0.000115（估算口径见页内）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `python3 test_impl.py` 与关键边界样例，确认修复后 6/6 通过，耗时合计 69.42 ms，diff +10/-1 行未退化后再切换并保留回滚路径。复查安排（D17-new-005）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「库仑计数充放电积分与符号校验主机模型」）。

### 实测记录与可复现数据（D17-new-005）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | 库仑计数充放电积分与符号校验主机模型；电池 / 电量计；失败：首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。记录 D17-new-005 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-005） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-005） |
| 关键 diff 与改动行数 | 新增 10 行、删除 1 行（hunks=1）；变更前 2 行→变更后 11 行；涉及源码/测试合计 30 行（记录 D17-new-005） |
| 测试/编译结果 | 修复前 3/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-new-005） |
| 耗时（墙钟） | 修复前运行 34.05 ms；修复后运行 35.37 ms；合计 69.42 ms（本机实测，记录 D17-new-005） |
| Token/费用口径 | 输入估算 36 token、输出估算 87 token，按示例单价折算 \$0.000115；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-005） |
| 失败与修复过程 | 失败：首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。修复：保留电流符号按 µAh 整数四舍五入积分，校验容量、时间与电流范围。（记录 D17-new-005） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-005） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/coulomb-count`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-005） |

#### 控制台输出摘要（D17-new-005）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(1000, 3600, 2000) expected=1000000 got=1000000 / FAIL T02 args=(-500, 1800, 2000) expected=-250000 got=250000 / PASS T03 args=(200, 60, 2000) expected=3333 got=3333 / PASS T04 args=(0, 10, 2000) expected=0 got=0
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(0, 10, 2000) expected=0 got=0 / PASS T05 args=(100, 0, 2000) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(20000, 1, 2000) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-new-005）

```diff
--- before

+++ after

@@ -1,2 +1,11 @@

 def run(avg_ma, seconds, capacity_mah):
-    return int(abs(avg_ma) * seconds / 3.6)
+    if capacity_mah <= 0:
+        raise ValueError("cap")
+    if seconds <= 0:
+        raise ValueError("sec")
+    if avg_ma < -10000 or avg_ma > 10000:
+        raise ValueError("cur")
+    num = avg_ma * seconds * 1000
+    if num >= 0:
+        return (num + 1800) // 3600
+    return -((-num + 1800) // 3600)
```

## 核对矩阵：库仑计数充放电积分与符号校验主机模型（D17-new-005）

| 检查维度 | 「库仑计数充放电积分与符号校验主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-005） |
| 事实来源 | 是否标注 nRF52840 产品规格书版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-005） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-005） |
| 风险样例 | 是否覆盖首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。| 反例、日志或测试用例 | 记录 D17-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-005 |

## 反模式提醒（D17-new-005）

1. **误区（D17-new-005）：** 在「库仑计数充放电积分与符号校验主机模型」中把「主机模型实测案例 coulomb-count：电池 / 电量计；任务书、环境…」当口号，没有写成可执行验收标准（D17-new-005）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-005）：** 处理「库仑计数充放电积分与符号校验主机模型」时忽略首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。的触发条件，只按顺利路径测试（D17-new-005）；**纠正：** 为 D17-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-005）：** 撰写「库仑计数充放电积分与符号校验主机模型」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D17-new-005）；**纠正：** 回到 D17-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-005）：** 推进「库仑计数充放电积分与符号校验主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-005）；**纠正：** 对 D17-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-005）：** 交付「库仑计数充放电积分与符号校验主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-005）；**纠正：** 为 D17-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D17-new-005）

- [ ] 已写明「库仑计数充放电积分与符号校验主机模型」的范围、禁止项与完成定义（D17-new-005）
- [ ] 已核对 nRF52840 产品规格书的版本/章节并记录核验日期 2026-12-16（D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +10/-1 行… 与电池 / 电量计（库仑计数充放电积分与符号校验主机模型） 实际版本一致（D17-new-005）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）
- [ ] 已为首版取绝对值丢掉了放电电流符号，且未校验容量与时间参数。准备失败注入或反例检查（D17-new-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）

## 延伸阅读（D17-new-005）

- 配套深化页：[r04-deepen-005-coulomb-count-deepen.md](r04-deepen-005-coulomb-count-deepen.md)
- 同模块关联：[r04-009-crc8-frame.md](r04-009-crc8-frame.md)（补充：见「库仑计数充放电积分与符号校验主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「库仑计数充放电积分与符号校验主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「库仑计数充放电积分与符号校验主机模型」）

## 来源与核验日期（D17-new-005）

以下来源用于「库仑计数充放电积分与符号校验主机模型」口径核对（记录 D17-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-005）（补充：见「库仑计数充放电积分与符号校验主机模型」）

---

**上一篇**：[锂电池 OCV 查表插值与边界校验主机模型](./r04-004-battery-ocv.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck 占空比效率修正与压差保护主机模型](./r04-006-buck-duty.md)
