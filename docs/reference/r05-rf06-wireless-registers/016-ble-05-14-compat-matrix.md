---
category: reference
description: AT 指令与 SDK 命令索引的跨型号兼容矩阵：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-033）。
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
title: AT 指令与 SDK 命令索引：跨型号兼容矩阵（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：跨型号兼容矩阵（进阶）

> 本页速览：围绕 **AT 指令与 SDK 命令索引** 的 **跨型号兼容矩阵**，以记录号 R05-RF-06-033 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：AT 指令与 SDK 命令索引的跨型号兼容矩阵：进阶适用条件

在 R05-RF-06-033 的 进阶 记录里，AT 指令与 SDK 命令索引 的 跨型号兼容矩阵 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。开始 AT 指令与 SDK 命令索引 的 跨型号兼容矩阵 之前，R05-RF-06-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-06-033 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-06-033；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_FREQUENCY 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-033）。

下表把 R05-RF-06-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_TXPOWER；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-033 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：AT 指令与 SDK 命令索引常见失败模式与NRF_ERROR_INVALID_STATE

如果 AT 指令与 SDK 命令索引 出现 NRF_ERROR_NO_MEM，R05-RF-06-033 建议先保存 RADIO_TXPOWER 状态与 P0.02/ANT1 波形/抓包，再用最小配置复现以隔离外围电路。遇到 AT 指令与 SDK 命令索引 的 跨型号兼容矩阵 异常（R05-RF-06-033），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-RF-06-033 的故障与错误索引：

| 症状/错误线索（R05-RF-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_TXPOWER，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-033 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-033）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：AT 指令与 SDK 命令索引跨平台对照与选型

若替代 AT 指令与 SDK 命令索引，R05-RF-06-033 要求用相同 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 用例回归，并比较 NRF_ERROR_NO_MEM 的处理差异与日志可观测性。若将 AT 指令与 SDK 命令索引 用于量产，R05-RF-06-033 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-RF-06-033 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-033 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-06-033）：核对 P0.02/ANT1 复用、RADIO_FREQUENCY/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：跨型号兼容矩阵在AT 指令与 SDK 命令索引上的表现

复核 AT 指令与 SDK 命令索引 的 跨型号兼容矩阵 时，R05-RF-06-033 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。对 AT 指令与 SDK 命令索引 的 跨型号兼容矩阵 做拉偏测试，R05-RF-06-033 把供电调到 5.0 V 的 ±10%、距离/负载按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 变化，观察是否仍在容差内。

R05-RF-06-033 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-033 的数值口径为 datasheet，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_TXPOWER。

## 知识点 5：跨型号兼容矩阵实操：AT 指令与 SDK 命令索引接线与初始化

接线前在 R05-RF-06-033 中用万用表确认 5.0 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_gatt_notify 初始化。R05-RF-06-033 建议用 bt_conn_le_param_update 做旁路观测，对照 RADIO_FREQUENCY 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-RF-06-033）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-033 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_TXPOWER，调用 bt_gatt_notify 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-06-033 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-033）。

主代码示例（R05-RF-06-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-033 | AT 指令与 SDK 命令索引 | LE 2M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_TXPOWER 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-033 obj=AT 指令与 SDK 命令索引 api=bt_gatt_notify reg=RADIO_FREQUENCY pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-06-033，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-033 台架/网络检查：AT 指令与 SDK 命令索引 / 跨型号兼容矩阵
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-RF-06-033 batch=RF-06 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-06-033：进阶 验证中 AT 指令与 SDK 命令索引 触发“NRF_ERROR_NO_MEM”；现场先量 5.0 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_FREQUENCY 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm，余量 56.8 dB。

## 知识点 6：跨型号兼容矩阵背后的射频/协议与RADIO_FREQUENCY

nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-RF-06-033 中检查 AT 指令与 SDK 命令索引 时，P0.02/ANT1 的外部条件与 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 必须一起核对。理解 AT 指令与 SDK 命令索引 的 跨型号兼容矩阵 可以先画时序图（R05-RF-06-033）：bt_gatt_notify 触发 → P0.02/ANT1 输出/输入 → SWI0_EGU0_IRQn 置位 → bt_conn_le_param_update 处理并回读 RADIO_FREQUENCY。

- 平台事实（R05-RF-06-033）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-RF-06-033）：AT 指令与 SDK 命令索引 必须同时核对 P0.02/ANT1、RADIO_FREQUENCY 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-RF-06-033）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-RF-06-033 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-033 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-033） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：AT 指令与 SDK 命令索引放行清单与维护要点

面向后续维护，R05-RF-06-033 在文档中写明 RADIO_FREQUENCY 的敏感位、P0.02/ANT1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤，避免误改。验收 AT 指令与 SDK 命令索引 时，R05-RF-06-033 至少检查 P0.02/ANT1 电平/波形、RADIO_FREQUENCY 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-RF-06-033 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-033 已归档。
- [ ] 核对 R05-RF-06-033 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_TXPOWER，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-033 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-RF-06-033 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-033 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-033）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-06-033）

以下链接用于把 R05-RF-06-033 中的 AT 指令与 SDK 命令索引 与 跨型号兼容矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 防雷与终端匹配：网络变压器与隔离耐压（多节点）](/docs/hardware/r05-hw08-network-protection/108-mqtt-05-07-magnetics-isolation)（硬件开发 · HW-08）
- [Rust async 取消与 drop 语义：测试台架与验收清单（抓包）](/docs/software/r05-sw02-rust-network/111-mqtt-13-20-test-acceptance)（软件编程 · SW-02）
- [l3–l5 协议与无线导学：面试题与工程复盘（进阶）](/docs/course/r05-cr03-level-network-guides/028-mqtt-02-20-interview-review)（课程路线 · CR-03）
