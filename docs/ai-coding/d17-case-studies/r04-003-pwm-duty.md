---
title: "PWM 占空比千分比到比较寄存器主机模型"
description: "主机模型实测案例 pwm-duty：PWM / 定时器；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "pwm-duty · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz · RAM 8172352 kB · gcc gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1 · opencode 工作区会话 / DeepSeek V4.1 Flash 1017"
measured_at: 2026-12-16
measurement_kind: host-model
host_model_case: pwm-duty
sources:
  - "ESP-IDF ESP32-S3 LEDC 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/ledc.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 占空比千分比到比较寄存器主机模型

把「PWM 占空比千分比到比较寄存器主机模型」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D17-new-003：验收命令 `python3 test_impl.py`，通过标准为「修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑」，核验日期 2026-12-16。

## 本页信息卡：PWM 占空比千分比到比较寄存器主机…（D17-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | PWM / 定时器（PWM 占空比千分比到比较寄存器主机模型） · 记录 D17-new-003 |
| 主题焦点 | 主机模型实测案例 pwm-duty：PWM / 定时器；任务书、环境、命令、diff、测试、耗时、token/费用口径、失败与修复（非开发板实测） · 记录 D17-new-003 |
| 关键参数/锚点 | 命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 25 行 · 记录 D17-new-003 |
| 寄存器/事实/环境 | 环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node… · 记录 D17-new-003 |
| 主验证命令 | `python3 test_impl.py` · 记录 D17-new-003 |
| 验收指标 | 修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑 · 记录 D17-new-003 |
| 适用版本/核验日期 | 主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3；核验日期：2026-12-16 · 记录 D17-new-003 |

## 可核验事实清单（10 项）（D17-new-003）

- **事实 1：** 实测对象：pwm-duty「PWM 占空比千分比到比较寄存器主机模型」，领域 PWM / 定时器，记录 D17-new-003
- **事实 2：** 环境事实：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 / Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz / RAM 8172352 kB / gcc gcc (Debian 8.3.0-6) 8.3.0 / Python 3.7.3 / Node v24.14.1 / Git git version 2.20.1 / 模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- **事实 3：** 命令事实：完整执行为 `python3 test_impl.py`，修复前后均在 `pwm-duty` 目录运行
- **事实 4：** diff 事实：+5/-1 行（hunks=1），涉及源码/测试共 25 行
- **事实 5：** 测试事实：修复前 3/6（rc=1），修复后 6/6（rc=0），尾行 PASS 6/6（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- **事实 6：** 耗时事实：修复前 33.95 ms，修复后 45.77 ms，合计 79.72 ms（本机墙钟）
- **事实 7：** 费用口径：输入估算 35 token、输出估算 54 token，折算 \$7.5e-05（示例单价口径）
- **事实 8：** 缺陷与修复：首版未限制占空比 0–1000 与周期正整数，采用向下取整导致低占空比丢脉冲。修复：校验边界并按 (period×duty+500) / 1000 四舍五入得到比较值。
- **事实 9：** 验证层级：host-model（主机模型实测，非开发板实测），不得冒充上板波形或寄存器读回（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- **事实 10：** 来源与复现：ESP-IDF ESP32-S3 LEDC 文档等 2 项官方来源；实验目录 `/tmp/opencode/ai_r04_cases/pwm-duty`，核验日期 2026-12-16

## 场景拆解与适用边界：PWM 占空比千分比到比较寄存器主机…（D17-new-003）

用「PWM 占空比千分比到比较寄存器主机模型」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 pwm-duty 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及主机模型实测案例 pwm-duty：PWM / 定时器；任务书、环境、命令、diff、测试… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 LEDC 文档核对并标注验证方式（D17-new-003）。

若本页 pwm-duty 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 ESP-IDF ESP32-S3 LEDC 文档核对版本/章节 → 用 python3 test_impl.py 构造最小回归断言。修复后在记录 D17-new-003 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D17-new-003）

1. **范围与完成定义。** 面向「PWM 占空比千分比到比较寄存器主机模型」，先签任务卡再动手：完成条件为修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑，禁止修改与 PWM / 定时器的最小可复现主机模型实验与验收证据无关的文件、配置与依赖。记录 D17-new-003 的对象为 PWM / 定时器（PWM 占空比千分比到比较寄存器主机模型），范围为 PWM / 定时器的最小可复现主机模型实验与验收证据。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 ESP-IDF ESP32-S3 LEDC 文档，并附环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测。本页输入标识 pwm-duty，来源锚点 ESP-IDF ESP32-S3 LEDC 文档，禁止噪声整份编译日志、历史会话寒暄与与案例无关的仓库文件。
3. **事实参数与口径。** 事实层先锁定版本前提（主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3），再引用环境：Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU… 与命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 25 行；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D17-new-003：参数命令 `python3 test_impl.py`；diff +5/-1 行（hunks=1），源码与测试合计 25 行；手册依据主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3。
4. **执行步骤与复现。** 执行「PWM 占空比千分比到比较寄存器主机模型」时先把主机模型实测案例 pwm-duty：PWM / 定时器；任务书、环境、命令、diff、测试… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D17-new-003：基线命令 python3 test_impl.py，验证命令 python3 test_impl.py。
5. **验证方法与通过标准。** 对「PWM 占空比千分比到比较寄存器主机模型」的验收把修复前 3/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入命令输出、diff 摘要、修复前后测试计数与耗时 79.72 ms。通过标准（D17-new-003）：修复前失败可复现、修复后 6/6 测试通过且命令 `python3 test_impl.py` 可重跑；证据形态命令输出、diff 摘要、修复前后测试计数与耗时 79.72 ms。
6. **失败模式与纠偏。** 「PWM 占空比千分比到比较寄存器主机模型」的风险清单至少包含首版未限制占空比 0–1000 与周期正整数，采用向下取整导致低占空比丢脉冲。；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志（补充：见「PWM 占空比千分比到比较寄存器主机模型」）。反例记录（D17-new-003）：首版未限制占空比 0–1000 与周期正整数，采用向下取整导致低占空比丢脉冲。；次级风险把主机模型实测结果冒充开发板上板实测，或只保留成功日志而丢失失败与修复证据（补充：见「PWM 占空比千分比到比较寄存器主机模型」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「PWM 占空比千分比到比较寄存器主机模型」）。边界记录（D17-new-003）：实测源码与日志保存在本机临时目录，不含密钥与客户数据；页面明确标注 host-model，不代表上板验证；成本口径输入估算 35 token、输出估算 54 token，按示例单价折算 \$7.5e-05（估算口径见页内）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `python3 test_impl.py` 与关键边界样例，确认修复后 6/6 通过，耗时合计 79.72 ms，diff +5/-1 行未退化后再切换并保留回滚路径。复查安排（D17-new-003）：下次重跑 python3 test_impl.py 并更新主机模型实测（host-model，非开发板实测）日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；3.7.3（补充：见「PWM 占空比千分比到比较寄存器主机模型」）。

### 实测记录与可复现数据（D17-new-003）

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | PWM 占空比千分比到比较寄存器主机模型；PWM / 定时器；失败：首版未限制占空比 0–1000 与周期正整数，采用向下取整导致低占空比丢脉冲。记录 D17-new-003 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM 8172352 kB；gcc gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型 opencode 工作区会话 / DeepSeek V4.1 Flash 1017（记录 D17-new-003） |
| 完整命令 | `python3 test_impl.py`（记录 D17-new-003） |
| 关键 diff 与改动行数 | 新增 5 行、删除 1 行（hunks=1）；变更前 2 行→变更后 6 行；涉及源码/测试合计 25 行（记录 D17-new-003） |
| 测试/编译结果 | 修复前 3/6 通过（rc=1）；修复后 6/6 通过（rc=0）；输出尾行：PASS 6/6（记录 D17-new-003） |
| 耗时（墙钟） | 修复前运行 33.95 ms；修复后运行 45.77 ms；合计 79.72 ms（本机实测，记录 D17-new-003） |
| Token/费用口径 | 输入估算 35 token、输出估算 54 token，按示例单价折算 \$7.5e-05；口径：输入按任务书+修复前源码字符数/4 估算 token，输出按修复后源码字符数/4 估算；费用按示例单价输入 0.30、输出 1.20 美元/百万 token 折算，只作口径对比，不代表实际账单。（记录 D17-new-003） |
| 失败与修复过程 | 失败：首版未限制占空比 0–1000 与周期正整数，采用向下取整导致低占空比丢脉冲。修复：校验边界并按 (period×duty+500) / 1000 四舍五入得到比较值。（记录 D17-new-003） |
| 验证层级与边界 | **主机模型实测（host-model，非开发板实测）**：本页只证明主机模型/协议逻辑复现与修复，不代表开发板上板实测；不得冒充上板波形或寄存器读回（记录 D17-new-003） |
| 可复现步骤 | 进入实验目录 `/tmp/opencode/ai_r04_cases/pwm-duty`，运行 `python3 test_impl.py`，对比修复前后测试计数、diff 与耗时（记录 D17-new-003） |

#### 控制台输出摘要（D17-new-003）

```text
# 修复前退出码 rc=1；输出尾行：
PASS T01 args=(0, 1000) expected=0 got=0 / PASS T02 args=(1000, 1000) expected=1000 got=1000 / PASS T03 args=(333, 1000) expected=333 got=333 / FAIL T04 args=(1500, 1000) expected='EXC:ValueError' got=1500
# 修复后退出码 rc=0；输出尾行：
PASS T04 args=(1500, 1000) expected='EXC:ValueError' got='EXC:ValueError' / PASS T05 args=(-1, 1000) expected='EXC:ValueError' got='EXC:ValueError' / PASS T06 args=(500, 0) expected='EXC:ValueError' got='EXC:ValueError' / PASS 6/6
```

#### 关键 diff（D17-new-003）

```diff
--- before

+++ after

@@ -1,2 +1,6 @@

 def run(duty_permille, period):
-    return (period * duty_permille) // 1000
+    if period < 1:
+        raise ValueError("period")
+    if duty_permille < 0 or duty_permille > 1000:
+        raise ValueError("duty")
+    return (period * duty_permille + 500) // 1000
```

## 检查维度对照：PWM 占空比千分比到比较寄存器主机…（D17-new-003）

| 检查维度 | 「PWM 占空比千分比到比较寄存器主机模型」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D17-new-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 LEDC 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D17-new-003） |
| 执行复现 | `python3 test_impl.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D17-new-003） |
| 风险样例 | 是否覆盖首版未限制占空比 0–1000 与周期正整数… | 反例、日志或测试用例 | 记录 D17-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D17-new-003 |

## 常见误区（D17-new-003）

1. **误区（D17-new-003）：** 在「PWM 占空比千分比到比较寄存器主机模型」中把「主机模型实测案例 pwm-duty：PWM / 定时器；任务书、环境、命令…」当口号，没有写成可执行验收标准（D17-new-003）；**纠正：** 改写为运行 `python3 test_impl.py` 并通过修复前失败可复现、修复后 6/6 测试通过且命令 `python3…，留档输出与未覆盖边界。
2. **误区（D17-new-003）：** 处理「PWM 占空比千分比到比较寄存器主机模型」时忽略首版未限制占空比 0–1000 与周期正整数… 的触发条件，只按顺利路径测试（D17-new-003）；**纠正：** 为 D17-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D17-new-003）：** 撰写「PWM 占空比千分比到比较寄存器主机模型」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 LEDC 文档（D17-new-003）；**纠正：** 回到 D17-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D17-new-003）：** 推进「PWM 占空比千分比到比较寄存器主机模型」时放任范围扩张、密钥进入上下文或无关文件被改写（D17-new-003）；**纠正：** 对 D17-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D17-new-003）：** 交付「PWM 占空比千分比到比较寄存器主机模型」时只记录成功结果，不保存失败尝试、耗时与成本口径（D17-new-003）；**纠正：** 为 D17-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D17-new-003）

- [ ] 已写明「PWM 占空比千分比到比较寄存器主机模型」的范围、禁止项与完成定义（D17-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 LEDC 文档的版本/章节并记录核验日期 2026-12-16（D17-new-003）
- [ ] 已确认关键参数命令 `python3 test_impl.py`；diff +5/-1 行… 与 PWM / 定时器（PWM 占空比千分比到比较寄存器主机模型… 实际版本一致（D17-new-003）
- [ ] 已运行 `python3 test_impl.py` 并保存输出、退出码或波形/日志证据（D17-new-003）（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- [ ] 已为首版未限制占空比 0–1000 与周期正整数… 准备失败注入或反例检查（D17-new-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D17-new-003）（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D17-new-003）（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D17-new-003）（补充：见「PWM 占空比千分比到比较寄存器主机模型」）

## 深化与延伸（D17-new-003）

- 配套深化页：[r04-deepen-003-pwm-deadtime-deepen.md](r04-deepen-003-pwm-deadtime-deepen.md)
- 同模块关联：[r04-002-adc-oversample.md](r04-002-adc-oversample.md)（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- 跨模块阅读 D20：[r04-001-revision-log.md](../d20-maintenance-antipatterns/r04-001-revision-log.md)（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 占空比千分比到比较寄存器主机模型」）

## 来源与核验日期（D17-new-003）

以下来源用于「PWM 占空比千分比到比较寄存器主机模型」口径核对（记录 D17-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 LEDC 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/ledc.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/ledc.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-003）（补充：见「PWM 占空比千分比到比较寄存器主机模型」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-003）（补充：见「PWM 占空比千分比到比较寄存器主机模型」）

---

**上一篇**：[ADC 过采样平均与移位舍入主机模型](./r04-002-adc-oversample.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[锂电池 OCV 查表插值与边界校验主机模型](./r04-004-battery-ocv.md)
