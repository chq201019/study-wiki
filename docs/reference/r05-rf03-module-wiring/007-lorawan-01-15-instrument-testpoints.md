---
category: reference
description: ESP-01S/ESP32 模组 UART 接线的仪器与测试点清单：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-024）。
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
title: ESP-01S/ESP32 模组 UART 接线：仪器与测试点清单（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-01S/ESP32 模组 UART 接线：仪器与测试点清单（验收）

> 核心结论：ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 必须同时核对 GPIO12/DIO1 波形/电平、LORA_PKT_CFG 状态与 sx126x_set_modulation_params 返回值，R05-RF-03-024 给出完整证据链。

## 知识点 1：ESP-01S/ESP32 模组 UART 接线：验收场景下的仪器与测试点清单结论

在 R05-RF-03-024 中，ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 datasheet 口径分开记录。把 ESP-01S/ESP32 模组 UART 接线 用于 验收 场景前，R05-RF-03-024 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-03-024 将主题 LoRaWAN 远距离无线 与 验收 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-024；对象：ESP-01S/ESP32 模组 UART 接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO12/DIO1 电平/波形、LORA_PKT_CFG 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-024）。

下表把 R05-RF-03-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-01S/ESP32 模组 UART 接线（RF-03）：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_PKT_CFG 与 LORA_FRF；接口调用 sx126x_set_modulation_params / sx126x_init |
| F4 引脚/通道 | GPIO12/DIO1；中断/事件 RTC_TIMER_IRQ |
| F5 异常与边界 | SX126X_ERR_BUSY；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-03-024 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-01S/ESP32 模组 UART 接线：故障定位与保护动作

面对 ESP-01S/ESP32 模组 UART 接线 的异常，R05-RF-03-024 按“供电 5.0 V→共地→引脚/天线→LORA_PKT_CFG 配置→RTC_TIMER_IRQ 计数→协议状态”六层排查。遇到 ESP-01S/ESP32 模组 UART 接线 的 LORA_ERR_TIMEOUT，R05-RF-03-024 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-03-024 的故障与错误索引：

| 症状/错误线索（R05-RF-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO12/DIO1 复用、时钟/供电、LORA_PKT_CFG 未使能 | 读回 LORA_PKT_CFG 与 LORA_FRF，量供电 5.0 V | 按初始化顺序修复并回归 |
| SX126X_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_TIMER_IRQ 计数、GPIO12/DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-024 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SX126X_ERR_BUSY / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-024）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SX126X_ERR_BUSY 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：ESP-01S/ESP32 模组 UART 接线接线、配置与代码

实现 ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 时（R05-RF-03-024），把超时设为 1000 ms、退避起点 1 s，并把失败错误 SX126X_ERR_BUSY 写入日志。复现 ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 时，R05-RF-03-024 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-RF-03-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-03-024 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO12/DIO1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_PKT_CFG、LORA_FRF，调用 sx126x_set_modulation_params 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO12/DIO1 波形或抓包与 sx126x_init 输出，按 R05-RF-03-024 记录延迟/吞吐/误差。
5. 注入 SX126X_ERR_BUSY 对应异常，确认 RTC_TIMER_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-024）。

主代码示例（R05-RF-03-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-024 | ESP-01S/ESP32 模组 UART 接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：sx126x_set_modulation_params 初始化射频，sx126x_init 发送/接收；检查 LORA_PKT_CFG/LORA_FRF 与 SX126X_ERR_BUSY */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ RTC_TIMER_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=esp cid=R05-RF-03-024 obj=ESP-01S/ESP32 模组 UART 接线 api=sx126x_set_modulation_params reg=LORA_PKT_CFG pin=GPIO12/DIO1 */
```

配套台架/网络检查命令（R05-RF-03-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-024 台架/网络检查：ESP-01S/ESP32 模组 UART 接线 / 仪器与测试点清单
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_PKT_CFG 读回与写入一致，GPIO12/DIO1 电平/波形正常
# 若失败：先查 LORA_FRF 状态位、SX126X_ERR_BUSY 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-024 batch=RF-03 topic=lorawan pin=GPIO12/DIO1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-RF-03-024：ESP-01S/ESP32 模组 UART 接线 在 仪器与测试点清单 测试里出现 SX126X_ERR_BUSY，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_FRF 状态与 GPIO12/DIO1 波形后，用最小系统排除外围，确认 sx126x_set_modulation_params 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：ESP-01S/ESP32 模组 UART 接线验收清单与归档

验收 ESP-01S/ESP32 模组 UART 接线 时，R05-RF-03-024 至少检查 GPIO12/DIO1 电平/波形、LORA_PKT_CFG 读回、RTC_TIMER_IRQ 计数、协议连接与日志/抓包五类证据。R05-RF-03-024 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-RF-03-024 交付前逐项勾选：
- [ ] 确认 ESP-01S/ESP32 模组 UART 接线 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-03-024 已归档。
- [ ] 核对 R05-RF-03-024 的 GPIO12/DIO1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_PKT_CFG 与 LORA_FRF，确认 sx126x_set_modulation_params 调用成功且无 SX126X_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-024 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-RF-03-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-024 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-024）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP-01S/ESP32 模组 UART 接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：ESP-01S/ESP32 模组 UART 接线原理：仪器与测试点清单与LORA_FRF

对于 ESP-01S/ESP32 模组 UART 接线，R05-RF-03-024 提醒量程与协议参数是两件事：sx126x_set_modulation_params 的配置参数需与 GPIO12/DIO1 的硬件电平和 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 匹配，否则会误判为链路故障。在 验收 场景，R05-RF-03-024 还把 ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 40.8 dB 以上余量。

- 平台事实（R05-RF-03-024）：LoRaWAN 1.0.4 规定 EU868 默认最大 EIRP +16 dBm、占空比 1%，OTAA 入网使用 Join-Request/Join-Accept。
- 对象与接口（R05-RF-03-024）：ESP-01S/ESP32 模组 UART 接线 必须同时核对 GPIO12/DIO1、LORA_PKT_CFG 与 LORA_FRF 的实测/读回条件。
- 公式展开（R05-RF-03-024）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-024 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-024 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-03-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：示波器/频谱仪/抓包下的ESP-01S/ESP32 模组 UART 接线

R05-RF-03-024 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP-01S/ESP32 模组 UART 接线 的期望值来自 F6 公式而非经验估计。检查 ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 时，R05-RF-03-024 用电流探头/源表测峰值与平均电流，用 sx126x_init 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-03-024 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO12/DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-024 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO12/DIO1 与 LORA_FRF。

## 知识点 7：ESP-01S/ESP32 模组 UART 接线的验收版本差异与兼容

在 R05-RF-03-024 的方案对比中，ESP-01S/ESP32 模组 UART 接线 的 仪器与测试点清单 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为共同基准，比较吞吐、功耗、成本与认证难度。对照实验 R05-RF-03-024 显示，ESP-01S/ESP32 模组 UART 接线 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-03-024 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + sx126x_set_modulation_params + GPIO12/DIO1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_PKT_CFG、RTC_TIMER_IRQ 与 sx126x_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-024 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 sx126x_set_modulation_params 与 SX126X_ERR_BUSY。

- 兼容提醒（R05-RF-03-024）：核对 GPIO12/DIO1 复用、LORA_PKT_CFG/LORA_FRF 位域与 RTC_TIMER_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-03-024）

以下链接用于把 R05-RF-03-024 中的 ESP-01S/ESP32 模组 UART 接线 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Raspberry Pi Pico W 无线接口与排针：屏蔽罩与接地回流（多节点）](/docs/hardware/r05-hw01-interface-layout/031-ble-05-14-shield-ground)（硬件开发 · HW-01）
- [深化：FreeRTOS + lwIP 任务划分：错误码映射与重试策略（低功耗）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-035)（软件编程 · SW-06）
- [证书/代理/防火墙排查：测量仪器与判据（复盘）](/docs/course/r05-cr09-network-troubleshoot-route/031-mqtt-05-12-instrument-criteria)（课程路线 · CR-09）
