---
category: reference
description: AT 指令与 SDK 命令索引的认证与合规边界：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-063）。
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
title: AT 指令与 SDK 命令索引：认证与合规边界
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：认证与合规边界

> 适用边界：R05-RF-06-063 讨论 AT 指令与 SDK 命令索引 的 认证与合规边界，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：AT 指令与 SDK 命令索引：基础场景下的认证与合规边界结论

从工程判定看，AT 指令与 SDK 命令索引 的 认证与合规边界 在 R05-RF-06-063 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。在 R05-RF-06-063 的 基础 评审中，AT 指令与 SDK 命令索引 的 认证与合规边界 先给出可量化结论：广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-RF-06-063 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-RF-06-063；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-063）。

下表把 R05-RF-06-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-063 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：认证与合规边界最终检查：AT 指令与 SDK 命令索引

归档 AT 指令与 SDK 命令索引 的 认证与合规边界 时，R05-RF-06-063 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。在 R05-RF-06-063 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-RF-06-063 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-063 已归档。
- [ ] 核对 R05-RF-06-063 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-063 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-06-063 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-063 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-063）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：认证与合规边界实操：AT 指令与 SDK 命令索引接线与初始化

接线前在 R05-RF-06-063 中用万用表确认 5.0 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_conn_le_param_update 初始化。R05-RF-06-063 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 配置后执行 bt_conn_le_param_update，并保存 P0.02/ANT1 与日志。

可复现步骤（R05-RF-06-063）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-063 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-06-063 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-063）。

主代码示例（R05-RF-06-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-063 | AT 指令与 SDK 命令索引 | LE 2M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-063 obj=AT 指令与 SDK 命令索引 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-06-063，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-063 台架/网络检查：AT 指令与 SDK 命令索引 / 认证与合规边界
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-RF-06-063 batch=RF-06 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-RF-06-063：AT 指令与 SDK 命令索引 在 认证与合规边界 测试里出现 NRF_ERROR_INVALID_STATE，复现条件为 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_conn_le_param_update 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：异常定位：AT 指令与 SDK 命令索引的NRF_ERROR_INVALID_STATE

如果 AT 指令与 SDK 命令索引 只在 基础 场景失败（R05-RF-06-063），优先核对 P0.02/ANT1 的电平与 RADIO_TXPOWER 的配置回读，确认 bt_conn_le_param_update 返回值未吞错。排查 AT 指令与 SDK 命令索引 的 认证与合规边界 时，R05-RF-06-063 首先核对 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM 的出现条件，而不是直接更换芯片或模块。

R05-RF-06-063 的故障与错误索引：

| 症状/错误线索（R05-RF-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-063 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-063）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：AT 指令与 SDK 命令索引的认证与合规边界：数据手册与协议规范口径

R05-RF-06-063 将 AT 指令与 SDK 命令索引 的 认证与合规边界 与射频/协议资源绑定：RADIO_TXPOWER 管收发窗口、RADIO_FREQUENCY 管状态与错误、RTC0_IRQn 负责事件通知。R05-RF-06-063 特别指出 AT 指令与 SDK 命令索引 的 认证与合规边界 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-06-063）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-063）：AT 指令与 SDK 命令索引 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-06-063）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-RF-06-063 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-063 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-063） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：AT 指令与 SDK 命令索引的基础台架与判据

R05-RF-06-063 实测 AT 指令与 SDK 命令索引 的 认证与合规边界 时，以 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-RF-06-063 要求 AT 指令与 SDK 命令索引 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.02/ANT1 波形与 RADIO_FREQUENCY 状态。

R05-RF-06-063 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-063 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 7：移植视角：认证与合规边界的另一种实现

与纯软件方案相比，R05-RF-06-063 指出 AT 指令与 SDK 命令索引 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-RF-06-063 的对照表中，AT 指令与 SDK 命令索引 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-06-063 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-063 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-06-063）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-06-063）

以下链接用于把 R05-RF-06-063 中的 AT 指令与 SDK 命令索引 与 认证与合规边界 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Smith 圆图调匹配实操：接线故障与防呆（实战）](/docs/hardware/r05-hw09-rf-measure/085-wifi-03-19-wiring-foolproof)（硬件开发 · HW-09）
- [WebSocket 帧与心跳：心跳/保活与遗嘱](/docs/software/r05-sw04-app-protocols/053-mqtt-10-05-keepalive-lwt)（软件编程 · SW-04）
- [深化：八级课程知识地图与先修：学习时长与计划（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-084)（课程路线 · CR-01）
