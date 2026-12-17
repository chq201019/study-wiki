---
title: "价格与许可事实核验：电量计均衡 R04 实战"
description: "核对官方定价页、许可证文本与更新时间；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r04", "幻觉与事实核验", "新写", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 价格与许可事实核验：电量计均衡 R04 实战

「价格与许可事实核验：电量计均衡 R04 实战」面向需要交付结果的读者：读完应能说清对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /…、关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置… 与如何证明结果正确。 本页记录 D14-new-011：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 工程锚点表：价格与许可事实核验：电量计均衡…（D14-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D14-new-011 |
| 主题焦点 | 核对官方定价页、许可证文本与更新时间；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D14-new-011 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D14-new-011 · 记录 D14-new-011 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D14-new-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-new-011 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D14-new-011） · 记录 D14-new-011 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-new-011 |

## 核验事实列表（D14-new-011）

- **事实 1：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 2：** STM32G4 OPAMP 可组成差分/跟随放大，ADC 负责采集检流与电芯分压（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 3：** ESP32-S3 ADC1 可周期采样电芯分压与 NTC 电压，需注意输入衰减与校准（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 4：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 5：** 库仑计数以积分电流×时间得到 mAh，再除以标称容量得到 SOC 百分比（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 6：** OCV 查表建议静置 30 min 以上以减小极化电压影响，并按温度修正（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 7：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 8：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1124/4095、Vref 3300 mV 换算约 905 mV；PWM 周期 2220 tick、占空比 514‰ 对应比较值 1141（D14-new-011）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）

## 场景拆解与适用边界：价格与许可事实核验：电量计均衡…（D14-new-011）

「价格与许可事实核验：电量计均衡 R04 实战」不假设读者已记住手册细节，因此把对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。

页面 D14-new-011 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1124/4095、Vref 3300 mV → 905 mV；周期 2220 tick、占空比 514‰ → 比较值 1141；620 mA 经 30 mΩ 检流 → 186 mV；输入 920 token、输出 920 token 按 0.30/1.20 美元每百万 token 估算 $0.00138。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。

## 交付要点（8 条）（D14-new-011）

1. **范围与完成定义。** 处理「价格与许可事实核验：电量计均衡 R04 实战」时先把完成定义落成可执行条件：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；改动范围限定在 电量计与电池均衡 的规格、实现、测试与验收证据（D14-new-011），不顺手重构无关模块。 记录 D14-new-011 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D14-new-011）。
2. **输入证据与上下文。** 上下文从 nRF52840 产品规格书 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 核对官方定价页、许可证文本与更新时间；结合 电量计与电池均衡（nRF52840 SAADC… 直接相关的行号窗口。 本页输入标识 price-license-check，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 核对复位值与写后读回（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。 核验口径 D14-new-011：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。 步骤记录 D14-new-011：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 nRF52840 SAADC / STM32G4…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。 通过标准（D14-new-011）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。
6. **失败模式与纠偏。** 「价格与许可事实核验：电量计均衡 R04 实战」的风险清单至少包含 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D14-new-011）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「价格与许可事实核验：电量计均衡 R04 实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D14-new-011）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。 复查安排（D14-new-011）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）。

### 事实核验记录与验证阶梯（D14-new-011）

```yaml
# R04 事实核验记录（D14-new-011）
claim: "核对官方定价页、许可证文本与更新时间；结合 电量计与电池均衡（nRF52840 SAADC /…"
sources:
  - name: "nRF52840 产品规格书"
    verified_at: "2026-12-16"
    version_section: "nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-new-011） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-new-011 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 风险矩阵：价格与许可事实核验：电量计均衡…（D14-new-011）

| 检查维度 | 「价格与许可事实核验：电量计均衡 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-new-011） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-new-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-new-011） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D14-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-new-011 |

## 反模式提醒（D14-new-011）

1. **误区（D14-new-011）：** 在「价格与许可事实核验：电量计均衡 R04 实战」中把「核对官方定价页、许可证文本与更新时间；结合 电量计与电池均衡…」当口号，没有写成可执行验收标准（D14-new-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D14-new-011）：** 处理「价格与许可事实核验：电量计均衡 R04 实战」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D14-new-011）；**纠正：** 为 D14-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-new-011）：** 撰写「价格与许可事实核验：电量计均衡 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D14-new-011）；**纠正：** 回到 D14-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-new-011）：** 推进「价格与许可事实核验：电量计均衡 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-new-011）；**纠正：** 对 D14-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-new-011）：** 交付「价格与许可事实核验：电量计均衡 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-new-011）；**纠正：** 为 D14-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D14-new-011）

- [ ] 已写明「价格与许可事实核验：电量计均衡 R04 实战」的范围、禁止项与完成定义（D14-new-011）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）

## 参考与互链（D14-new-011）

- R04 配套深化页：[r04-deepen-011-price-license-check-boundary.md](r04-deepen-011-price-license-check-boundary.md)
- 同模块关联：[r04-008-datasheet-fact-table.md](r04-008-datasheet-fact-table.md)（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）

## 来源与核验日期（D14-new-011）

以下来源用于「价格与许可事实核验：电量计均衡 R04 实战」口径核对（记录 D14-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）（补充：见「价格与许可事实核验：电量计均衡 R04 实战」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-011）
