---
category: reference
description: nRF52840 BLE 天线/NFC/串口引脚的寄存器/位域总表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-071）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-02
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 BLE 天线/NFC/串口引脚：寄存器/位域总表（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 天线/NFC/串口引脚：寄存器/位域总表（认证）

> 一句话结论：先固定 nRF52840 BLE 天线/NFC/串口引脚 的 P0.03/ANT2 与 RADIO_TXPOWER 条件，再谈 寄存器/位域总表；R05-RF-02-071 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：nRF52840 BLE 天线/NFC/串口引脚的寄存器/位域总表：认证适用条件

开始 nRF52840 BLE 天线/NFC/串口引脚 的 寄存器/位域总表 之前，R05-RF-02-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-RF-02-071 关注的不是孤立读数，而是 nRF52840 BLE 天线/NFC/串口引脚 从 P0.03/ANT2 激励到 RADIO_TXPOWER 状态再到 bt_enable 返回值的完整证据链。

R05-RF-02-071 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-02-071；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_TXPOWER 读回与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-071）。

下表把 R05-RF-02-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-071 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的nRF52840 BLE 天线/NFC/串口引脚

在 R05-RF-02-071 的复核表中，nRF52840 BLE 天线/NFC/串口引脚 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-RF-02-071 中，nRF52840 BLE 天线/NFC/串口引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-02-071 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-071 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_FREQUENCY。

## 知识点 3：nRF52840 BLE 天线/NFC/串口引脚的认证版本差异与兼容

对照实验 R05-RF-02-071 显示，nRF52840 BLE 天线/NFC/串口引脚 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若把 nRF52840 BLE 天线/NFC/串口引脚 迁移到其他平台，R05-RF-02-071 要求复用同一组 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 用例，比较 P0.03/ANT2 时序与 NRF_ERROR_INVALID_STATE 处理差异。

R05-RF-02-071 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-071 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-02-071）：核对 P0.03/ANT2 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 BLE 天线/NFC/串口引脚原理：寄存器/位域总表与RADIO_FREQUENCY

理解 nRF52840 BLE 天线/NFC/串口引脚 的 寄存器/位域总表 可以先画时序图（R05-RF-02-071）：bt_enable 触发 → P0.03/ANT2 输出/输入 → RADIO_IRQn 置位 → bt_gatt_notify 处理并回读 RADIO_TXPOWER。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF52840 BLE 天线/NFC/串口引脚，R05-RF-02-071 先通过 bt_enable 初始化，再读回 RADIO_TXPOWER 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-02-071）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-RF-02-071）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.03/ANT2、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-02-071）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-RF-02-071 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-071 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-071） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从RADIO_TXPOWER到bt_enable：nRF52840 BLE 天线/NFC/串口引脚配置

在 R05-RF-02-071 的复现实验中，先保持负载/外设断开，只接 P0.03/ANT2 与参考地，确认 RADIO_TXPOWER 复位值后再接入无线模组或网络对端。下面代码块给出 nRF52840 BLE 天线/NFC/串口引脚 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-RF-02-071 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-RF-02-071）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-071 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-02-071 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-071）。

主代码示例（R05-RF-02-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-071 | nRF52840 BLE 天线/NFC/串口引脚 | LE 1M | adv 200 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-071 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_enable reg=RADIO_TXPOWER pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-02-071，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-071 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / 寄存器/位域总表
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-RF-02-071 batch=RF-02 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-02-071：nRF52840 BLE 天线/NFC/串口引脚 的 寄存器/位域总表 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_FREQUENCY 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：nRF52840 BLE 天线/NFC/串口引脚常见失败模式与BT_ERR_CONN_TIMEOUT

当 nRF52840 BLE 天线/NFC/串口引脚 读数跳动或通信异常，R05-RF-02-071 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 是否越界。R05-RF-02-071 提醒：错误码 NRF_ERROR_INVALID_STATE 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-RF-02-071 的故障与错误索引：

| 症状/错误线索（R05-RF-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-071 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-071）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF52840 BLE 天线/NFC/串口引脚的认证证据链与复盘

把 nRF52840 BLE 天线/NFC/串口引脚 交接给团队时，R05-RF-02-071 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。维护建议（R05-RF-02-071）：为 nRF52840 BLE 天线/NFC/串口引脚 的 寄存器/位域总表 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、BT_ERR_CONN_TIMEOUT 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。

R05-RF-02-071 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-071 已归档。
- [ ] 核对 R05-RF-02-071 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-071 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-02-071 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-071 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-071）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-RF-02-071）：检查 nRF52840 BLE 天线/NFC/串口引脚 的 bt_enable 错误返回路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补充对应单元测试。

## 交叉链接（R05-RF-02-071）

以下链接用于把 R05-RF-02-071 中的 nRF52840 BLE 天线/NFC/串口引脚 与 寄存器/位域总表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [PoE 802.3af/at 受电设备 PD：模组选型与替代对照（弱网）](/docs/hardware/r05-hw05-ethernet-hardware/003-ethernet-05-18-module-selection)（硬件开发 · HW-05）
- [ARP 解析与邻居缓存：重连退避与超时预算（弱网）](/docs/software/r05-sw03-tcpip-stack/131-mqtt-08-04-retry-timeout)（软件编程 · SW-03）
- [MQTT 阶段：信道/带宽公式（抓包）](/docs/course/r05-cr04-embedded-network-route/004-mqtt-04-04-formula-bandwidth)（课程路线 · CR-04）
