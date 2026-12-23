---
title: "深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘"
description: "成本与配额复盘：围绕「锂电池充电与保护场景下的寄存器转储与复位值对比」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r04-007-reg-dump-diff.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "GDB 文档 · https://sourceware.org/gdb/documentation/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘

把「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D05-deepen-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 事实速查表：深化：锂电池充电与保护场景下的寄存器…（D05-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D05-deepen-007 |
| 主题焦点 | 成本与配额复盘：围绕「锂电池充电与保护场景下的寄存器转储与复位值对比」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D05-deepen-007 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D05-deepen-007 · 记录 D05-deepen-007 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D05-deepen-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D05-deepen-007 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D05-deepen-007） · 记录 D05-deepen-007 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D05-deepen-007 |

## 本页事实清单（D05-deepen-007）

- **事实 1：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 2：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 4：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 5：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 6：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 7：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 8：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1641/4095、Vref 3300 mV 换算约 1322 mV；PWM 周期 2737 tick、占空比 230‰ 对应比较值 630（D05-deepen-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）

## 场景拆解与适用边界：深化：锂电池充电与保护场景下的寄存器…（D05-deepen-007）

这是一页可以照着执行的「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

若要把本页 reg-dump-diff-cost 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D05-deepen-007）。

场景补充（reg-dump-diff-cost）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-007） 记录（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。

## 实践要点速览（D05-deepen-007）

1. **范围与完成定义。** 面向「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」，先签任务卡再动手：完成条件为完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…，禁止修改与锂电池充电与保护的规格、实现、测试与验收证据（D05-deepen-007） 无关的文件、配置与依赖。记录 D05-deepen-007 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D05-deepen-007）。
2. **输入证据与上下文。** 整理「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…，按需层只给与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 reg-dump-diff-cost，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 核对复位值与写后读回（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。核验口径 D05-deepen-007：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。步骤记录 D05-deepen-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。通过标准（D05-deepen-007）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。
6. **失败模式与纠偏。** 重点检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。反例记录（D05-deepen-007）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。边界记录（D05-deepen-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。复查安排（D05-deepen-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）。

### 调试最小闭环与假设记录（D05-deepen-007）

```bash
#  调试最小闭环（D05-deepen-007）
# 1) 固定环境、版本与基线
uname -a; git rev-parse --short HEAD; git diff --stat && git diff --check && idf.py set-target esp32s3 && idf.py build
# 2) 运行失败用例并保存原始日志（不要只贴最后一行）
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-007.before.log 2>&1; echo before_rc=$?
# 3) 只提取首个错误、时间戳窗口与相关寄存器/波形解码
grep -n -m 20 -E 'ERROR|FAIL|panic|timeout|NACK|OVER|FAULT|OVF' /tmp/r04_D05-deepen-007.before.log || true
# 4) 单变量修复后复验并对比 diff 与耗时
idf.py set-target esp32s3 && idf.py build > /tmp/r04_D05-deepen-007.after.log 2>&1; echo after_rc=$?
git diff --stat && git diff --check
```

| 假设编号 | 预测 | 验证命令 | 实测结论 |
| --- | --- | --- | --- |
| H1-07 | 最可能是充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | `idf.py set-target esp32s3 &&…` | 失败可复现（D05-deepen-007） |
| H2-07 | 边界输入触发错误路径 | 注入边界与超时 | 记录 D05-deepen-007 |
| H3-07 | 锂电池充电与保护供电或时序偏差 | 对照手册与示波器/日志 | 待复核时保留证据 |

## 证据与判定表：深化：锂电池充电与保护场景下的寄存器…（D05-deepen-007）

| 检查维度 | 「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D05-deepen-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D05-deepen-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D05-deepen-007） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D05-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D05-deepen-007 |

## 常见误区（D05-deepen-007）

1. **误区（D05-deepen-007）：** 在「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配…」中把「成本与配额复盘：围绕「锂电池充电与保护场景下的寄存器转储与复位值对比」补充…」当口号，没有写成可执行验收标准（D05-deepen-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D05-deepen-007）：** 处理「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D05-deepen-007）；**纠正：** 为 D05-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D05-deepen-007）：** 撰写「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D05-deepen-007）；**纠正：** 回到 D05-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D05-deepen-007）：** 推进「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配…」时放任范围扩张、密钥进入上下文或无关文件被改写（D05-deepen-007）；**纠正：** 对 D05-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D05-deepen-007）：** 交付「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D05-deepen-007）；**纠正：** 为 D05-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D05-deepen-007）

- [ ] 已写明「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」的范围、禁止项与完成定义（D05-deepen-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）

## 相关页面（D05-deepen-007）

- 基础页：[r04-007-reg-dump-diff.md](r04-007-reg-dump-diff.md)
- 同模块关联：[r04-deepen-009-debug-pack-redact-version.md](r04-deepen-009-debug-pack-redact-version.md)（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- 跨模块阅读 D08：[r04-001-large-refactor-split.md](../d08-ai-refactoring/r04-001-large-refactor-split.md)（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）

## 来源与核验日期（D05-deepen-007）

以下来源用于「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本…」口径核对（记录 D05-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- GDB 文档：[https://sourceware.org/gdb/documentation/](https://sourceware.org/gdb/documentation/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）
- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-007）（补充：见「深化：锂电池充电与保护场景下的寄存器转储与复位值对比——成本与配额复盘」）

---

**上一篇**：[串口日志时间戳对齐与裁剪：ADC 采样校准实战——检查清单与验收门禁](./r04-deepen-006-serial-log-align-checklist.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[过流/超时故障注入与恢复复现——面向模拟前端的操作与验收——安全与权限边界](./r04-deepen-008-fault-inject-recovery-security.md)
