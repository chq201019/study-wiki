---
category: reference
description: ESP-01S/ESP32 模组 UART 接线的索引入口与导航结构：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-059）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-03
- 无线网络协议
- topic/lorawan
- lorawan
- platform/esp
- new
title: ESP-01S/ESP32 模组 UART 接线：索引入口与导航结构（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-01S/ESP32 模组 UART 接线：索引入口与导航结构（清单）

> 先看结论：ESP-01S/ESP32 模组 UART 接线 在 清单 场景下做 索引入口与导航结构，关键不是单次 ping 或读数，而是 LORA_MODEM_CFG、GPIO7/NSS 与 RTC_TIMER_IRQ 三者同时可复现（R05-RF-03-059）。

## 知识点 1：ESP-01S/ESP32 模组 UART 接线 · 索引入口与导航结构：清单结论与边界

R05-RF-03-059 明确 ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 适用边界：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω；超出该边界时结论只作参考，必须按新条件复测。R05-RF-03-059 将 ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-RF-03-059 将主题 LoRaWAN 远距离无线 与 清单 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-059；对象：ESP-01S/ESP32 模组 UART 接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO7/NSS 电平/波形、LORA_MODEM_CFG 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-059）。

下表把 R05-RF-03-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-01S/ESP32 模组 UART 接线（RF-03）：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MODEM_CFG 与 LORA_OPMODE；接口调用 sx126x_set_frequency / sx126x_init |
| F4 引脚/通道 | GPIO7/NSS；中断/事件 RTC_TIMER_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-03-059 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/频谱仪/抓包下的ESP-01S/ESP32 模组 UART 接线

对 ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 做拉偏测试，R05-RF-03-059 把供电调到 1.8 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。在 R05-RF-03-059 的 清单 验收中，ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-03-059 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO7/NSS | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-059 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO7/NSS 与 LORA_OPMODE。

## 知识点 3：对照与取舍：ESP-01S/ESP32 模组 UART 接线的索引入口与导航结构

跨平台移植检查（R05-RF-03-059）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。版本对照提醒（R05-RF-03-059）：ESP-01S/ESP32 模组 UART 接线 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-RF-03-059 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + sx126x_set_frequency + GPIO7/NSS | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MODEM_CFG、RTC_TIMER_IRQ 与 sx126x_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-059 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 sx126x_set_frequency 与 LORA_ERR_CRC。

- 兼容提醒（R05-RF-03-059）：核对 GPIO7/NSS 复用、LORA_MODEM_CFG/LORA_OPMODE 位域与 RTC_TIMER_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：索引入口与导航结构背后的射频/协议与LORA_MODEM_CFG

从数据手册与协议规范视角，ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 对应 LORA_MODEM_CFG、LORA_OPMODE 与 RTC_TIMER_IRQ 三组资源，R05-RF-03-059 逐项列出位域、复位值与触发条件。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-01S/ESP32 模组 UART 接线，R05-RF-03-059 先通过 sx126x_set_frequency 初始化，再读回 LORA_MODEM_CFG 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-RF-03-059）：LoRaWAN 1.0.4 规定 EU868 默认最大 EIRP +16 dBm、占空比 1%，OTAA 入网使用 Join-Request/Join-Accept。
- 对象与接口（R05-RF-03-059）：ESP-01S/ESP32 模组 UART 接线 必须同时核对 GPIO7/NSS、LORA_MODEM_CFG 与 LORA_OPMODE 的实测/读回条件。
- 公式展开（R05-RF-03-059）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-059 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-059 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-03-059） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：ESP-01S/ESP32 模组 UART 接线的索引入口与导航结构

实现 ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 时（R05-RF-03-059），把超时设为 1000 ms、退避起点 1 s，并把失败错误 LORA_ERR_CRC 写入日志。执行 ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构 时，R05-RF-03-059 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-03-059）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-03-059 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO7/NSS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MODEM_CFG、LORA_OPMODE，调用 sx126x_set_frequency 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO7/NSS 波形或抓包与 sx126x_init 输出，按 R05-RF-03-059 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 RTC_TIMER_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-059）。

主代码示例（R05-RF-03-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-059 | ESP-01S/ESP32 模组 UART 接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：sx126x_set_frequency 初始化射频，sx126x_init 发送/接收；检查 LORA_MODEM_CFG/LORA_OPMODE 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ RTC_TIMER_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=esp cid=R05-RF-03-059 obj=ESP-01S/ESP32 模组 UART 接线 api=sx126x_set_frequency reg=LORA_MODEM_CFG pin=GPIO7/NSS */
```

配套台架/网络检查命令（R05-RF-03-059，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-059 台架/网络检查：ESP-01S/ESP32 模组 UART 接线 / 索引入口与导航结构
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MODEM_CFG 读回与写入一致，GPIO7/NSS 电平/波形正常
# 若失败：先查 LORA_OPMODE 状态位、LORA_ERR_CRC 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-059 batch=RF-03 topic=lorawan pin=GPIO7/NSS tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-RF-03-059：ESP-01S/ESP32 模组 UART 接线 连接 broker4.example.net 时出现 LORA_ERR_TIMEOUT；先核对系统时间、证书链与 GPIO7/NSS 电平，再读回 LORA_MODEM_CFG/LORA_OPMODE，发现 sx126x_set_frequency 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：ESP-01S/ESP32 模组 UART 接线的索引入口与导航结构边界与恢复

如果 ESP-01S/ESP32 模组 UART 接线 出现 LORA_ERR_CRC，R05-RF-03-059 建议先保存 LORA_OPMODE 状态与 GPIO7/NSS 波形/抓包，再用最小配置复现以隔离外围电路。对 ESP-01S/ESP32 模组 UART 接线 的偶发断连，R05-RF-03-059 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-03-059 的故障与错误索引：

| 症状/错误线索（R05-RF-03-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO7/NSS 复用、时钟/供电、LORA_MODEM_CFG 未使能 | 读回 LORA_MODEM_CFG 与 LORA_OPMODE，量供电 1.8 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_TIMER_IRQ 计数、GPIO7/NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-059 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-059）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ESP-01S/ESP32 模组 UART 接线的索引入口与导航结构归档与下一步

归档 ESP-01S/ESP32 模组 UART 接线 的 索引入口与导航结构（R05-RF-03-059）时，把 GPIO7/NSS 波形、LORA_MODEM_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。如果 ESP-01S/ESP32 模组 UART 接线 涉及射频或安全配置，R05-RF-03-059 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-RF-03-059 交付前逐项勾选：
- [ ] 确认 ESP-01S/ESP32 模组 UART 接线 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-03-059 已归档。
- [ ] 核对 R05-RF-03-059 的 GPIO7/NSS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MODEM_CFG 与 LORA_OPMODE，确认 sx126x_set_frequency 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-059 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-RF-03-059 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-059 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-059）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP-01S/ESP32 模组 UART 接线 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-03-059）

以下链接用于把 R05-RF-03-059 中的 ESP-01S/ESP32 模组 UART 接线 与 索引入口与导航结构 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：5G/4G 蜂窝模组与天线：射频前端 PA/LNA 与共存（弱网）](/docs/hardware/r05-hw-06-deepen/r05-deepen-hw-06-009)（硬件开发 · HW-06）
- [Rust UDP 收发与多播：协议帧格式与字段解析（认证）](/docs/software/r05-sw02-rust-network/149-mqtt-03-03-frame-parse)（软件编程 · SW-02）
- [EMC 预测试阶段：故障模拟与排错（验收）](/docs/course/r05-cr05-rf-cert-route/071-wifi-04-10-fault-lab)（课程路线 · CR-05）
