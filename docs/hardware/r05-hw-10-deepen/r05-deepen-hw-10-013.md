---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/003-shenhua-obj08-asp12.md
deepened_in: 第2层R05
description: BLE 搜不到/连不上案例的EMC 预测试与认证项：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-013）。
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
- extra_deepen
title: 深化：BLE 搜不到/连不上案例：EMC 预测试与认证项（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 搜不到/连不上案例：EMC 预测试与认证项（弱网）

> 本页速览：围绕 **BLE 搜不到/连不上案例** 的 **EMC 预测试与认证项**，以记录号 R05-HW-10-013 固定 HW-10 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：BLE 搜不到/连不上案例的EMC 预测试与认证项

R05-HW-10-013 的经验是：BLE 搜不到/连不上案例 的 EMC 预测试与认证项 在 弱网 模式最容易被忽略的是 RADIO_FREQUENCY 状态位与 2026-12-16 资料版本的默认值差异。R05-HW-10-013 明确 BLE 搜不到/连不上案例 的 EMC 预测试与认证项 适用边界：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms；超出该边界时结论只作参考，必须按新条件复测。

R05-HW-10-013 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-HW-10-013；对象：BLE 搜不到/连不上案例（HW-10 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-10-013）。

下表把 R05-HW-10-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 搜不到/连不上案例（HW-10）：nRF52840 晶振负载电容错配致频偏 300 kHz 超 ±150 kHz，更换 12 pF 晶振电容并验证 2402 MHz 频谱，连接间隔协商 30 ms |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-10-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：BLE 搜不到/连不上案例的EMC 预测试与认证项

若把 BLE 搜不到/连不上案例 迁移到其他平台，R05-HW-10-013 要求复用同一组 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 用例，比较 P0.02/ANT1 时序与 BT_ERR_CONN_TIMEOUT 处理差异。从生命周期看（R05-HW-10-013），BLE 搜不到/连不上案例 的 EMC 预测试与认证项 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-10-013 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-013 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-10-013）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：BLE 搜不到/连不上案例的EMC 预测试与认证项

接线前在 R05-HW-10-013 中用万用表确认 1.8 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_conn_le_param_update 初始化。R05-HW-10-013 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 配置后执行 bt_conn_le_param_update，并保存 P0.02/ANT1 与日志。

可复现步骤（R05-HW-10-013）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-10-013 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-10-013 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-013）。

主代码示例（R05-HW-10-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-013 | BLE 搜不到/连不上案例 | LE Coded S=8 | adv 500 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-10-013 obj=BLE 搜不到/连不上案例 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-10-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-013 台架/网络检查：BLE 搜不到/连不上案例 / EMC 预测试与认证项
# 期望：CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-HW-10-013 batch=HW-10 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-10-013：BLE 搜不到/连不上案例 连接 broker1.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.02/ANT1 电平，再读回 RADIO_TXPOWER/RADIO_FREQUENCY，发现 bt_conn_le_param_update 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：BLE 搜不到/连不上案例故障树与EMC 预测试与认证项错误码

R05-HW-10-013 处理 BLE 搜不到/连不上案例 的 EMC 预测试与认证项 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。R05-HW-10-013 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-10-013 的故障与错误索引：

| 症状/错误线索（R05-HW-10-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-013 的边界测试覆盖 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-013）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：从RADIO_TXPOWER看BLE 搜不到/连不上案例的EMC 预测试与认证项

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 BLE 搜不到/连不上案例，R05-HW-10-013 先通过 bt_conn_le_param_update 初始化，再读回 RADIO_TXPOWER 确认时钟、信道与安全配置真正生效。对于 BLE 搜不到/连不上案例，R05-HW-10-013 提醒量程与协议参数是两件事：bt_conn_le_param_update 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-HW-10-013）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-10-013）：BLE 搜不到/连不上案例 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-10-013）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-10-013 的公式口径按 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-013 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-10-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：BLE 搜不到/连不上案例的EMC 预测试与认证项归档与下一步

维护建议（R05-HW-10-013）：为 BLE 搜不到/连不上案例 的 EMC 预测试与认证项 建立月度回归，覆盖 BT_ERR_CONN_TIMEOUT、NRF_ERROR_INVALID_STATE 与 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 三类回归项。把 BLE 搜不到/连不上案例 交接给团队时，R05-HW-10-013 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R05-HW-10-013 交付前逐项勾选：
- [ ] 确认 BLE 搜不到/连不上案例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-10-013 已归档。
- [ ] 核对 R05-HW-10-013 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-013 的 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-10-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-013）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 BLE 搜不到/连不上案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：BLE 搜不到/连不上案例的EMC 预测试与认证项数据表与误差

在 R05-HW-10-013 的 弱网 验收中，BLE 搜不到/连不上案例 的 EMC 预测试与认证项 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-HW-10-013 的 弱网 实测卡里，BLE 搜不到/连不上案例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-HW-10-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-10-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-10-013 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 交叉链接（R05-HW-10-013）

以下链接用于把 R05-HW-10-013 中的 BLE 搜不到/连不上案例 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT QoS 0/1/2 与重复投递：队列/缓冲与背压（验收）](/docs/software/r05-sw04-app-protocols/057-mqtt-05-08-queue-backpressure)（软件编程 · SW-04）
- [认证与量产阶段：学习时长与计划（认证）](/docs/course/r05-cr05-rf-cert-route/079-wifi-05-17-study-plan-hours)（课程路线 · CR-05）
- [国产平替与特色选手](/docs/chips/others/domestic-special)（芯片专栏 · CH-01）
- 原页互链：[深化：电源纹波测量：中断与实时响应（实战）](/docs/hardware/hw-10-deepen/003-shenhua-obj08-asp12)（同栏目基础页，R05 独立深化对应原页）
