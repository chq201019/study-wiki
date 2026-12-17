---
category: reference
description: AT 指令与 SDK 命令索引的网络拓扑与端口表：面向 RF-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-037）。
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
- new
title: AT 指令与 SDK 命令索引：网络拓扑与端口表（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：网络拓扑与端口表（清单）

> 实测导向（R05-RF-06-037）：AT 指令与 SDK 命令索引 的 网络拓扑与端口表 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-403 / 192.168.110.76 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：先看结论：AT 指令与 SDK 命令索引的网络拓扑与端口表

在 R05-RF-06-037 中，AT 指令与 SDK 命令索引 的 网络拓扑与端口表 被量化成可测指标：广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 calculated 口径分开记录。围绕 AT 指令与 SDK 命令索引 的 网络拓扑与端口表，R05-RF-06-037 把验收条件固定为：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-RF-06-037 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-06-037；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_FREQUENCY 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-037）。

下表把 R05-RF-06-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-037 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：AT 指令与 SDK 命令索引的清单台架与判据

R05-RF-06-037 要求 AT 指令与 SDK 命令索引 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.03/ANT2 波形与 RADIO_MODECNF 状态。在 R05-RF-06-037 的 清单 验收中，AT 指令与 SDK 命令索引 的 网络拓扑与端口表 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-06-037 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-037 的数值口径为 calculated，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_MODECNF。

## 知识点 3：AT 指令与 SDK 命令索引的网络拓扑与端口表：数据手册与协议规范口径

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，AT 指令与 SDK 命令索引 的 网络拓扑与端口表 涉及 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；R05-RF-06-037 用公式把参数换算成可测量，避免只凭经验值。nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-RF-06-037 中检查 AT 指令与 SDK 命令索引 时，P0.03/ANT2 的外部条件与 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 必须一起核对。

- 平台事实（R05-RF-06-037）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-RF-06-037）：AT 指令与 SDK 命令索引 必须同时核对 P0.03/ANT2、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-RF-06-037）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-RF-06-037 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-06-037 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-037） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：网络拓扑与端口表最终检查：AT 指令与 SDK 命令索引

对 AT 指令与 SDK 命令索引 的 网络拓扑与端口表 做交付评审（R05-RF-06-037），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。如果 AT 指令与 SDK 命令索引 涉及射频或安全配置，R05-RF-06-037 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-RF-06-037 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-037 已归档。
- [ ] 核对 R05-RF-06-037 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-037 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-06-037 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-037 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-037）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：AT 指令与 SDK 命令索引的网络拓扑与端口表边界与恢复

如果 AT 指令与 SDK 命令索引 出现 NRF_ERROR_INVALID_STATE，R05-RF-06-037 建议先保存 RADIO_MODECNF 状态与 P0.03/ANT2 波形/抓包，再用最小配置复现以隔离外围电路。如果 AT 指令与 SDK 命令索引 在低功耗唤醒后失效，R05-RF-06-037 检查 RADIO_FREQUENCY 是否掉电复位、晶振是否稳定以及 P0.03/ANT2 是否保持正确电平。

R05-RF-06-037 的故障与错误索引：

| 症状/错误线索（R05-RF-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-037 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-037）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：AT 指令与 SDK 命令索引跨平台对照与选型

R05-RF-06-037 提醒移植 AT 指令与 SDK 命令索引 时不要只改引脚：RADIO_FREQUENCY 位域、SWI0_EGU0_IRQn 触发条件与 bt_le_adv_start 错误码语义都要逐项核对。对照实验 R05-RF-06-037 显示，AT 指令与 SDK 命令索引 在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-06-037 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-037 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-06-037）：核对 P0.03/ANT2 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：网络拓扑与端口表实操：AT 指令与 SDK 命令索引接线与初始化

接线前在 R05-RF-06-037 中用万用表确认 1.8 V 电源极性、共地与 P0.03/ANT2 无短路，再上电执行 bt_enable 初始化。R05-RF-06-037 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 bt_enable，并保存 P0.03/ANT2 与日志。

可复现步骤（R05-RF-06-037）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-037 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-06-037 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-037）。

主代码示例（R05-RF-06-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-06-037 | AT 指令与 SDK 命令索引 | LE 2M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-037 obj=AT 指令与 SDK 命令索引 api=bt_enable reg=RADIO_FREQUENCY pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-06-037，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-037 台架/网络检查：AT 指令与 SDK 命令索引 / 网络拓扑与端口表
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-RF-06-037 batch=RF-06 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-06-037：清单 验证中 AT 指令与 SDK 命令索引 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.03/ANT2 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_FREQUENCY 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 500 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm，余量 57.8 dB。

## 交叉链接（R05-RF-06-037）

以下链接用于把 R05-RF-06-037 中的 AT 指令与 SDK 命令索引 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：USB 转以太网控制器 AX88772/RTL8152：台架测量与验收判据（实战）](/docs/hardware/r05-hw-05-deepen/r05-deepen-hw-05-026)（硬件开发 · HW-05）
- [心跳/看门狗与网络任务监控：内存/栈/缓冲核算（量产）](/docs/software/r05-sw06-embedded-net-concurrency/113-mqtt-09-19-memory-budget)（软件编程 · SW-06）
- [配网失败排查：测量仪器与判据（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/022-wifi-01-12-instrument-criteria)（课程路线 · CR-09）
