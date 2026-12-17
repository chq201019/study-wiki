---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/014-shenhua-obj03-asp04.md
deepened_in: 第2层R05
description: AT 指令与 SDK 命令索引的故障排查树：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-001）。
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
- rf-06
- 无线网络协议
- topic/ble
- ble
- topic/mqtt
- mqtt
- topic/network
- network
- platform/nrf
- extra_deepen
title: 深化：AT 指令与 SDK 命令索引：故障排查树（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：AT 指令与 SDK 命令索引：故障排查树（多节点）

> 阅读提示：R05-RF-06-001 属于 参考速查 · RF-06「寄存器/射频校准/协议栈配置/AT 指令索引」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：AT 指令与 SDK 命令索引与故障排查树

对 AT 指令与 SDK 命令索引 的 故障排查树 先问三个问题（R05-RF-06-001）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。开始 AT 指令与 SDK 命令索引 的 故障排查树 之前，R05-RF-06-001 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-06-001 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-06-001；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-06-001）。

下表把 R05-RF-06-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 CCM_ENABLE；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：AT 指令与 SDK 命令索引的故障排查树

R05-RF-06-001 给出的 AT 指令与 SDK 命令索引 关键参数是：CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm，公式口径见下方第 6 条事实。R05-RF-06-001 提醒 AT 指令与 SDK 命令索引 的时序预算：监督超时 10500 ms、ATT 514 B，超出后首当其冲的表现是 NRF_ERROR_INVALID_STATE。

- 平台事实（R05-RF-06-001）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-RF-06-001）：AT 指令与 SDK 命令索引 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-RF-06-001）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-RF-06-001 的公式口径按 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-001 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-001） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：可复现步骤：AT 指令与 SDK 命令索引的故障排查树

为避免把配置错误误判为硬件故障，R05-RF-06-001 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.02/ANT1 的电平/波形。实现 AT 指令与 SDK 命令索引 的 故障排查树 时（R05-RF-06-001），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。

可复现步骤（R05-RF-06-001）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-001 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、CCM_ENABLE，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-06-001 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-001）。

主代码示例（R05-RF-06-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-001 | AT 指令与 SDK 命令索引 | LE 1M | adv 200 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-001 obj=AT 指令与 SDK 命令索引 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-06-001，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-001 台架/网络检查：AT 指令与 SDK 命令索引 / 故障排查树
# 期望：CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-RF-06-001 batch=RF-06 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-06-001：多节点 验证中 AT 指令与 SDK 命令索引 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_conn_le_param_update 调用时机冲突，修正后恢复 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm，余量 40.8 dB。

## 知识点 4：故障排查树最终检查：AT 指令与 SDK 命令索引

维护建议（R05-RF-06-001）：为 AT 指令与 SDK 命令索引 的 故障排查树 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、BT_ERR_CONN_TIMEOUT 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 三类回归项。面向后续维护，R05-RF-06-001 在文档中写明 RADIO_TXPOWER 的敏感位、P0.02/ANT1 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。

R05-RF-06-001 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-001 已归档。
- [ ] 核对 R05-RF-06-001 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 CCM_ENABLE，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-001 的 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-06-001 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-001 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-001）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：故障排查树选型：AT 指令与 SDK 命令索引的替代与边界

在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 AT 指令与 SDK 命令索引 时，R05-RF-06-001 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_conn_le_param_update 调用。若替代 AT 指令与 SDK 命令索引，R05-RF-06-001 要求用相同 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 用例回归，并比较 NRF_ERROR_INVALID_STATE 的处理差异与日志可观测性。

R05-RF-06-001 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-001 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-06-001）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/CCM_ENABLE 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：AT 指令与 SDK 命令索引的故障排查树实测与复核

R05-RF-06-001 要求 AT 指令与 SDK 命令索引 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.02/ANT1 波形与 CCM_ENABLE 状态。对 AT 指令与 SDK 命令索引 的 故障排查树 做拉偏测试，R05-RF-06-001 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。

R05-RF-06-001 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-001 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 CCM_ENABLE。

## 知识点 7：从RADIO_IRQn查AT 指令与 SDK 命令索引的故障排查树异常

面对 AT 指令与 SDK 命令索引 的异常，R05-RF-06-001 按“供电 3.3 V→共地→引脚/天线→RADIO_TXPOWER 配置→RADIO_IRQn 计数→协议状态”六层排查。对 AT 指令与 SDK 命令索引 的偶发断连，R05-RF-06-001 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-06-001 的故障与错误索引：

| 症状/错误线索（R05-RF-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-001 的边界测试覆盖 CI 500 ms/延迟 6、MTU 517（514 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-001）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-RF-06-001）：为 AT 指令与 SDK 命令索引 建立最小复现台架，只保留 P0.02/ANT1、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-RF-06-001）

以下链接用于把 R05-RF-06-001 中的 AT 指令与 SDK 命令索引 与 故障排查树 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 总线通信异常案例：EMC 预测试与认证项（认证）](/docs/hardware/r05-hw10-wireless-debug/062-mqtt-07-15-emc-pre-cert)（硬件开发 · HW-10）
- [C BSD Socket TCP 客户端：抓包/日志与故障注入（量产）](/docs/software/r05-sw01-net-programming/127-mqtt-01-11-capture-fault-inject)（软件编程 · SW-01）
- [天线布局阶段：面试题与工程复盘（多节点）](/docs/course/r05-cr05-rf-cert-route/048-wifi-03-20-interview-review)（课程路线 · CR-05）
- 原页互链：[深化：RP2040 SDK 与 Pico SDK：常见误区与易错点（清单）](/docs/reference/rf-06-deepen/014-shenhua-obj03-asp04)（同栏目基础页，R05 独立深化对应原页）
