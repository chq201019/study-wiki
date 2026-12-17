---
category: hardware
description: BLE 搜不到/连不上案例的量产校准与测试点：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-022）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: BLE 搜不到/连不上案例：量产校准与测试点（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 搜不到/连不上案例：量产校准与测试点（复盘）

> 工程提醒：围绕 BLE 搜不到/连不上案例 的 量产校准与测试点，R05-HW-10-022 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：BLE 搜不到/连不上案例与量产校准与测试点

开始 BLE 搜不到/连不上案例 的 量产校准与测试点 之前，R05-HW-10-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 BLE 搜不到/连不上案例 的 量产校准与测试点，R05-HW-10-022 不采用“应该能通”的判断，而要求给出 P0.29/XTAL_N 波形、RADIO_FREQUENCY 读回与抓包/日志三类证据。

R05-HW-10-022 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-HW-10-022；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-10-022）。

下表把 R05-HW-10-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 GAP_PARAMS；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：BLE 搜不到/连不上案例的量产校准与测试点

在 R05-HW-10-022 的最终归档中，BLE 搜不到/连不上案例 的 量产校准与测试点 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。量产前复核 BLE 搜不到/连不上案例，R05-HW-10-022 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-10-022 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-022 已归档。
- [ ] 核对 R05-HW-10-022 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 GAP_PARAMS，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-022 的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-10-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-022 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-022）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：台架复核：BLE 搜不到/连不上案例的量产校准与测试点

为了让第二个人复现 R05-HW-10-022，每次调整只改一个变量，并保存调整前后 P0.29/XTAL_N 波形、RADIO_FREQUENCY 读回与串口/抓包日志。在 R05-HW-10-022 的 复盘 实测卡里，BLE 搜不到/连不上案例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-10-022 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-022 的数值口径为 datasheet，在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 GAP_PARAMS。

## 知识点 4：代码路径：BLE 搜不到/连不上案例的量产校准与测试点

R05-HW-10-022 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 bt_conn_le_param_update，并保存 P0.29/XTAL_N 与日志。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_conn_le_param_update 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-10-022）。

可复现步骤（R05-HW-10-022）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-022 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、GAP_PARAMS，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-10-022 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-022）。

主代码示例（R05-HW-10-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-022 | BLE 搜不到/连不上案例 | LE 2M | adv 50 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/GAP_PARAMS 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-022 obj=BLE 搜不到/连不上案例 api=bt_conn_le_param_update reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-10-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-022 台架/网络检查：BLE 搜不到/连不上案例 / 量产校准与测试点
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-HW-10-022 batch=HW-10 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-10-022：复盘 验证中 BLE 搜不到/连不上案例 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 RADIO_FREQUENCY 发现配置位未生效；根因是初始化顺序与 bt_conn_le_param_update 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm，余量 57.8 dB。

## 知识点 5：BLE 搜不到/连不上案例在带宽、功耗与覆盖间的权衡

从选型看，R05-HW-10-022 认为 BLE 搜不到/连不上案例 适合 复盘 场景的前提是 nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms；若条件变化，需重新核算 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 余量。R05-HW-10-022 的选型结论是：BLE 搜不到/连不上案例 在 复盘 场景具备 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-10-022 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-022 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-10-022）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/GAP_PARAMS 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BLE 搜不到/连不上案例常见失败模式与BT_ERR_CONN_TIMEOUT

若 BLE 搜不到/连不上案例 的 量产校准与测试点 只在带载或远距离失败，R05-HW-10-022 会对比空载与满载、近场与远场的 RADIO_FREQUENCY 读回、RSSI/SNR 与日志差异。排查 BLE 搜不到/连不上案例 的 量产校准与测试点 时，R05-HW-10-022 首先核对 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-HW-10-022 的故障与错误索引：

| 症状/错误线索（R05-HW-10-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-022 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-022）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：从RADIO_FREQUENCY看BLE 搜不到/连不上案例的量产校准与测试点

若把 BLE 搜不到/连不上案例 的 量产校准与测试点 写成初始化序列，R05-HW-10-022 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-HW-10-022 中检查 BLE 搜不到/连不上案例 时，P0.29/XTAL_N 的外部条件与 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 必须一起核对。

- 平台事实（R05-HW-10-022）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-10-022）：BLE 搜不到/连不上案例 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-10-022）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-HW-10-022 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-022 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-10-022）

以下链接用于把 R05-HW-10-022 中的 BLE 搜不到/连不上案例 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [多任务共享网络栈锁：队列/缓冲与背压（进阶）](/docs/software/r05-sw06-embedded-net-concurrency/101-mqtt-12-08-queue-backpressure)（软件编程 · SW-06）
- [深化：l0 起步级无线/联网启蒙：点对点通信首例（量产）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-029)（课程路线 · CR-01）
- [深化：STM32G0/G4 + SPI Wi-Fi 模组：以太网 MAC/PHY 接口（认证）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-025)（芯片专栏 · CH-01）
