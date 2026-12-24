---
title: "深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界"
description: "安全与权限边界：围绕「充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收」补充运放/电桥模拟前端场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "analog-frontend"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r04-008-battery-bms.md"
manual_ref: "STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界

「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」的讨论对象是 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D15-deepen-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 本页信息卡：深化：充电 IC、电量计与 BMS…（D15-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D15-deepen-008 |
| 主题焦点 | 安全与权限边界：围绕「充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收」补充运放/电桥模拟前端场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-008 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D15-deepen-008 · 记录 D15-deepen-008 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D15-deepen-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-008 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D15-deepen-008） · 记录 D15-deepen-008 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D15-deepen-008）；核验日期：2026-12-16 · 记录 D15-deepen-008 |

## 可核验事实清单（10 项）（D15-deepen-008）

- **事实 1：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 2：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 3：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 4：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 5：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 6：** 两点标定用零点与满量程原始码计算增益与偏置，避免把未校准值当测量值（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 7：** 差分输入需保证共模电平在运放与 ADC 允许范围内，否则输出饱和（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 8：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1855/4095、Vref 3300 mV 换算约 1494 mV；PWM 周期 2951 tick、占空比 444‰ 对应比较值 1310（D15-deepen-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）

## 场景拆解与适用边界：深化：充电 IC、电量计与 BMS…（D15-deepen-008）

这是一页可以照着执行的「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

本页 battery-bms-security 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及安全与权限边界：围绕「充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收」补充… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D15-deepen-008）。

页面 D15-deepen-008 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1855/4095、Vref 3300 mV → 1494 mV；周期 2951 tick、占空比 444‰ → 比较值 1310；1351 mA 经 11 mΩ 检流 → 148 mV；输入 1651 token、输出 751 token 按 0.30/1.20 美元每百万 token 估算 \$0.001396。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。

## 关键结论与口径（D15-deepen-008）

1. **范围与完成定义。** 处理「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」时先把完成定义落成可执行条件：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；改动范围限定在运放/电桥模拟前端的规格、实现、测试与验收证据（D15-deepen-008），不顺手重构无关模块。记录 D15-deepen-008 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为运放/电桥模拟前端的规格、实现、测试与验收证据（D15-deepen-008）。
2. **输入证据与上下文。** 为「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 battery-bms-security，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…），再引用 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 与电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。核验口径 D15-deepen-008：参数电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D15-deepen-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 OPAMP+ADC / ESP32-S3 ADC…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。通过标准（D15-deepen-008）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。
6. **失败模式与纠偏。** 「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」的风险清单至少包含输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D15-deepen-008）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D15-deepen-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。复查安排（D15-deepen-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）。

### 数据手册协作任务书与硬件核对（D15-deepen-008）

```markdown
#  嵌入式任务书（D15-deepen-008）
- 芯片/封装/版本：STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节
- 引脚与复用：电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络（截止频率按采样率/10 设计）
- 寄存器/地址/位域：STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准
- 时序/电气约束：电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1 kSPS 配 100 Hz 低通
- 任务：安全与权限边界：围绕「充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收」补充 运放/电桥模拟前端…
- 验收证据：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-008） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… | 原理图+寄存器读回 | 记录 D15-deepen-008 |
| 寄存器/位域 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准 | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1 kSPS… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例与故障注入 | 记录 D15-deepen-008 |

## 检查维度对照：深化：充电 IC、电量计与 BMS…（D15-deepen-008）

| 检查维度 | 「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-008） |
| 风险样例 | 是否覆盖输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D15-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-008 |

## 误区与纠正（D15-deepen-008）

1. **误区（D15-deepen-008）：** 在「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与…」中把「安全与权限边界：围绕「充电 IC、电量计与 BMS…」当口号，没有写成可执行验收标准（D15-deepen-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D15-deepen-008）：** 处理「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与…」时忽略输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化的触发条件，只按顺利路径测试（D15-deepen-008）；**纠正：** 为 D15-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-008）：** 撰写「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-deepen-008）；**纠正：** 回到 D15-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-008）：** 推进「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-008）；**纠正：** 对 D15-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-008）：** 交付「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-008）；**纠正：** 为 D15-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D15-deepen-008）

- [ ] 已写明「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全…」的范围、禁止项与完成定义（D15-deepen-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- [ ] 已确认关键参数电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- [ ] 已为输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化准备失败注入或反例检查（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）

## 深化与延伸（D15-deepen-008）

- 基础页：[r04-008-battery-bms.md](r04-008-battery-bms.md)
- 同模块关联：[r04-deepen-003-register-clock-tree-team.md](r04-deepen-003-register-clock-tree-team.md)
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）

## 来源与核验日期（D15-deepen-008）

以下来源用于「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操…」口径核对（记录 D15-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-008）（补充：见「深化：充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-008）

---

**上一篇**：[锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘](./r04-deepen-007-motor-driver-foc-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性](./r04-deepen-009-rtos-interrupt-version.md)
