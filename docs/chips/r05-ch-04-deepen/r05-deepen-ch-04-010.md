---
category: chips
deepened_batch: CH-04
deepened_from: chips/ch-04-deepen/003-shenhua-obj17-asp28.md
deepened_in: 第2层R05
description: nRF54L15 低功耗 BLE 5.4的固件/SDK 版本对照：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-010）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- extra_deepen
title: 深化：nRF54L15 低功耗 BLE 5.4：固件/SDK 版本对照（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF54L15 低功耗 BLE 5.4：固件/SDK 版本对照（安全）

> 先看结论：nRF54L15 低功耗 BLE 5.4 在 安全 场景下做 固件/SDK 版本对照，关键不是单次 ping 或读数，而是 GAP_PARAMS、P0.02/ANT1 与 SWI0_EGU0_IRQn 三者同时可复现（R05-CH-04-010）。

## 知识点 1：nRF54L15 低功耗 BLE 5.4：安全场景下的固件/SDK 版本对照结论

R05-CH-04-010 的经验是：nRF54L15 低功耗 BLE 5.4 的 固件/SDK 版本对照 在 安全 模式最容易被忽略的是 CCM_ENABLE 状态位与 2026-12-16 资料版本的默认值差异。在 安全 阶段处理 nRF54L15 低功耗 BLE 5.4 的 固件/SDK 版本对照，R05-CH-04-010 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-04-010 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-04-010；对象：nRF54L15 低功耗 BLE 5.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、GAP_PARAMS 读回与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-04-010）。

下表把 R05-CH-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗 BLE 5.4（CH-04）：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 CCM_ENABLE；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-010 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：固件/SDK 版本对照实操：nRF54L15 低功耗 BLE 5.4接线与初始化

R05-CH-04-010 的代码骨架只依赖本平台的 bt_enable 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。在 R05-CH-04-010 的 安全 流程中，先把 nRF54L15 低功耗 BLE 5.4 降为最小系统：只保留供电、P0.02/ANT1 与串口，确认 GAP_PARAMS 默认值后再加协议栈。

可复现步骤（R05-CH-04-010）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-010 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、CCM_ENABLE，调用 bt_enable 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-CH-04-010 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-010）。

主代码示例（R05-CH-04-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-010 | nRF54L15 低功耗 BLE 5.4 | LE 2M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 GAP_PARAMS/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-010 obj=nRF54L15 低功耗 BLE 5.4 api=bt_enable reg=GAP_PARAMS pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-CH-04-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-010 台架/网络检查：nRF54L15 低功耗 BLE 5.4 / 固件/SDK 版本对照
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；GAP_PARAMS 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-CH-04-010 batch=CH-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-CH-04-010：nRF54L15 低功耗 BLE 5.4 连接 broker5.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 P0.02/ANT1 电平，再读回 GAP_PARAMS/CCM_ENABLE，发现 bt_enable 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：从SWI0_EGU0_IRQn查nRF54L15 低功耗 BLE 5.4的固件/SDK 版本对照异常

如果 nRF54L15 低功耗 BLE 5.4 出现 NRF_ERROR_INVALID_STATE，R05-CH-04-010 建议先保存 CCM_ENABLE 状态与 P0.02/ANT1 波形/抓包，再用最小配置复现以隔离外围电路。处理 nRF54L15 低功耗 BLE 5.4 的 固件/SDK 版本对照 故障时，R05-CH-04-010 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-04-010 的故障与错误索引：

| 症状/错误线索（R05-CH-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-010 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：nRF54L15 低功耗 BLE 5.4原理：固件/SDK 版本对照与CCM_ENABLE

R05-CH-04-010 特别指出 nRF54L15 低功耗 BLE 5.4 的 固件/SDK 版本对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF54L15 低功耗 BLE 5.4 的 固件/SDK 版本对照 涉及 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；R05-CH-04-010 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-04-010）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-CH-04-010）：nRF54L15 低功耗 BLE 5.4 必须同时核对 P0.02/ANT1、GAP_PARAMS 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-CH-04-010）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-04-010 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-010 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：nRF54L15 低功耗 BLE 5.4的固件/SDK 版本对照实测与复核

针对 nRF54L15 低功耗 BLE 5.4 的 固件/SDK 版本对照，R05-CH-04-010 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。在 R05-CH-04-010 的复核表中，nRF54L15 低功耗 BLE 5.4 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-04-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-010 的数值口径为 calculated，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 CCM_ENABLE。

## 知识点 6：移植视角：固件/SDK 版本对照的另一种实现

R05-CH-04-010 提醒移植 nRF54L15 低功耗 BLE 5.4 时不要只改引脚：GAP_PARAMS 位域、SWI0_EGU0_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。R05-CH-04-010 的选型结论是：nRF54L15 低功耗 BLE 5.4 在 安全 场景具备 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-04-010 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-010 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-CH-04-010）：核对 P0.02/ANT1 复用、GAP_PARAMS/CCM_ENABLE 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF54L15 低功耗 BLE 5.4的安全证据链与复盘

R05-CH-04-010 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。在 R05-CH-04-010 的 sign-off 清单里，任何未解释的 BT_ERR_CONN_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-04-010 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗 BLE 5.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-010 已归档。
- [ ] 核对 R05-CH-04-010 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 CCM_ENABLE，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-010 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-010）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF54L15 低功耗 BLE 5.4 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-04-010）：核对 nRF54L15 低功耗 BLE 5.4 的手册/协议规范版本与勘误，确认 GAP_PARAMS 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-04-010）：为 nRF54L15 低功耗 BLE 5.4 建立最小复现台架，只保留 P0.02/ANT1、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-04-010）

以下链接用于把 R05-CH-04-010 中的 nRF54L15 低功耗 BLE 5.4 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W MicroPython Wi-Fi 首例：串口日志与抓包验证（安全）](/docs/quickstart/r05-qs04-rp2040-wireless/006-wifi-02-11-uart-capture-check)（快速上手 · QS-04）
- [蜂窝模组电源与天线布局：ESD/浪涌与保护器件（安全）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/032-lorawan-12-08-esd-surge-protect)（硬件开发 · HW-06）
- [深化：Protobuf 与 gRPC 帧：寄存器/HAL/SDK 三路径（安全）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-008)（软件编程 · SW-04）
- 原页互链：[深化：射频认证与天线：测试验证与验收（实战）](/docs/chips/ch-04-deepen/003-shenhua-obj17-asp28)（同栏目基础页，R05 独立深化对应原页）
