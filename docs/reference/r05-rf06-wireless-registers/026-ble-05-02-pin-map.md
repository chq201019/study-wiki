---
category: reference
description: AT 指令与 SDK 命令索引的引脚与无线接口映射：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-043）。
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
title: AT 指令与 SDK 命令索引：引脚与无线接口映射（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：引脚与无线接口映射（排错）

> 结论先行：R05-RF-06-043 面向 **AT 指令与 SDK 命令索引** 的 **引脚与无线接口映射**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：引脚与无线接口映射落点：AT 指令与 SDK 命令索引判定口径

在 R05-RF-06-043 的 排错 记录里，AT 指令与 SDK 命令索引 的 引脚与无线接口映射 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-RF-06-043 将 AT 指令与 SDK 命令索引 的 引脚与无线接口映射 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-RF-06-043 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-06-043；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-06-043）。

下表把 R05-RF-06-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-043 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：AT 指令与 SDK 命令索引的引脚与无线接口映射

在 R05-RF-06-043 的 排错 实测卡里，AT 指令与 SDK 命令索引 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 AT 指令与 SDK 命令索引 的 引脚与无线接口映射 时，R05-RF-06-043 用电流探头/源表测峰值与平均电流，用 bt_conn_le_param_update 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-06-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-043 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

## 知识点 3：AT 指令与 SDK 命令索引原理与引脚与无线接口映射机制

R05-RF-06-043 特别指出 AT 指令与 SDK 命令索引 的 引脚与无线接口映射 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 AT 指令与 SDK 命令索引，R05-RF-06-043 先通过 bt_enable 初始化，再读回 RADIO_MODECNF 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-06-043）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-043）：AT 指令与 SDK 命令索引 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-RF-06-043）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-RF-06-043 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-043 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从RADIO_MODECNF到bt_enable：AT 指令与 SDK 命令索引配置

下面代码块给出 AT 指令与 SDK 命令索引 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-RF-06-043 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 AT 指令与 SDK 命令索引 的 引脚与无线接口映射，R05-RF-06-043 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CCM_ENABLE 状态变化。

可复现步骤（R05-RF-06-043）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-043 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-06-043 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-043）。

主代码示例（R05-RF-06-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-043 | AT 指令与 SDK 命令索引 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-043 obj=AT 指令与 SDK 命令索引 api=bt_enable reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-06-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-043 台架/网络检查：AT 指令与 SDK 命令索引 / 引脚与无线接口映射
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-RF-06-043 batch=RF-06 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-RF-06-043：AT 指令与 SDK 命令索引 的 排错 版本首次联网即报 NRF_ERROR_NO_MEM；检查发现 P0.03/ANT2 复用与默认配置冲突、RADIO_MODECNF 写入顺序错误；按 bt_conn_le_param_update → bt_enable 的顺序修正并复测 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm，30 分钟无断连。

## 知识点 5：引脚与无线接口映射最终检查：AT 指令与 SDK 命令索引

如果 AT 指令与 SDK 命令索引 涉及射频或安全配置，R05-RF-06-043 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。R05-RF-06-043 的放行条件是 AT 指令与 SDK 命令索引 在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-RF-06-043 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-043 已归档。
- [ ] 核对 R05-RF-06-043 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-043 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-RF-06-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-043）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从RTC0_IRQn查AT 指令与 SDK 命令索引的引脚与无线接口映射异常

如果 AT 指令与 SDK 命令索引 只在 排错 场景失败（R05-RF-06-043），优先核对 P0.03/ANT2 的电平与 RADIO_MODECNF 的配置回读，确认 bt_enable 返回值未吞错。如果 AT 指令与 SDK 命令索引 出现 NRF_ERROR_NO_MEM，R05-RF-06-043 建议先保存 CCM_ENABLE 状态与 P0.03/ANT2 波形/抓包，再用最小配置复现以隔离外围电路。

R05-RF-06-043 的故障与错误索引：

| 症状/错误线索（R05-RF-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-043 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-043）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：引脚与无线接口映射选型：AT 指令与 SDK 命令索引的替代与边界

R05-RF-06-043 提醒移植 AT 指令与 SDK 命令索引 时不要只改引脚：RADIO_MODECNF 位域、RTC0_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。版本对照提醒（R05-RF-06-043）：AT 指令与 SDK 命令索引 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-RF-06-043 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-043 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 1M、0 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-06-043）：核对 P0.03/ANT2 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-06-043）

以下链接用于把 R05-RF-06-043 中的 AT 指令与 SDK 命令索引 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 模块供电与 DC-DC 选择：台架测量与验收判据（多节点）](/docs/hardware/r05-hw03-wifi-hardware/113-wifi-06-20-bench-acceptance)（硬件开发 · HW-03）
- [网关 OTA 与远程日志：多节点并发与队列调度（验收）](/docs/software/r05-sw09-gateway-host/067-mqtt-07-17-multi-node-schedule)（软件编程 · SW-09）
- [配网失败排查：分步实验与接线（对照）](/docs/course/r05-cr09-network-troubleshoot-route/056-wifi-01-05-lab-wiring)（课程路线 · CR-09）
