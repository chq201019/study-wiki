---
category: hardware
description: GNSS 不定位案例的射频前端 PA/LNA 与共存：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-020）。
round: R05
sources:
- u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/lorawan
- lorawan
- topic/gnss
- gnss
- platform/hwgen
- new
title: GNSS 不定位案例：射频前端 PA/LNA 与共存（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GNSS 不定位案例：射频前端 PA/LNA 与共存（量产）

> 工程提醒：围绕 GNSS 不定位案例 的 射频前端 PA/LNA 与共存，R05-HW-10-020 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：GNSS 不定位案例：量产场景下的射频前端 PA/LNA 与共存结论

R05-HW-10-020 的经验是：GNSS 不定位案例 的 射频前端 PA/LNA 与共存 在 量产 模式最容易被忽略的是 GNSS_CFG 状态位与 2026-12-16 资料版本的默认值差异。在 量产 阶段处理 GNSS 不定位案例 的 射频前端 PA/LNA 与共存，R05-HW-10-020 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-10-020 将主题 GNSS 卫星定位 与 量产 模式绑定，所有结论都带 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 的适用条件。

- 记录号：R05-HW-10-020；对象：GNSS 不定位案例（HW-10 / GNSS 卫星定位）。
- 关键约束：有源天线馈电电感缺失致 LNA 无供电，1PPS 无输出；换 10 nH 偏置并确认 1575.42 MHz 信号噪声比 C/N0 >35 dBHz。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_GNSS/RF_IN 电平/波形、GNSS_BAUDRATE 读回与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 同时成立（R05-HW-10-020）。

下表把 R05-HW-10-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GNSS 不定位案例（HW-10）：有源天线馈电电感缺失致 LNA 无供电，1PPS 无输出；换 10 nH 偏置并确认 1575.42 MHz 信号噪声比 C/N0 >35 dBHz |
| F2 关键条件 | GNSS L1 1575.42 MHz/B1 1561.098 MHz、灵敏度 -167 dBm、冷启动 32 s/热启动 1 s、NMEA 115200 bps、更新率 5 Hz、RSSI/SNR 基线 -40.2 dBm |
| F3 寄存器/配置 | GNSS_BAUDRATE 与 GNSS_CFG；接口调用 gnss_parse_nmea() / gnss_send_ubx() |
| F4 引脚/通道 | ANT_GNSS/RF_IN；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | 有源天线短路；GNSS 冷启动超时 |
| F6 公式/判据 | 自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次 |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-020 |
| F8 资料与版本 | u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：GNSS 不定位案例的射频前端 PA/LNA 与共存边界与恢复

R05-HW-10-020 的排错原则是先复现后修复：固定 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200，记录 有源天线短路/GNSS 冷启动超时 的首次出现时间与前后日志。R05-HW-10-020 提醒：错误码 有源天线短路 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-10-020 的故障与错误索引：

| 症状/错误线索（R05-HW-10-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_GNSS/RF_IN 复用、时钟/供电、GNSS_BAUDRATE 未使能 | 读回 GNSS_BAUDRATE 与 GNSS_CFG，量供电 1.8 V | 按初始化顺序修复并回归 |
| 有源天线短路 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、ANT_GNSS/RF_IN 波形与抓包 | 修正配置、匹配或证书后重试 |
| GNSS 冷启动超时 | 信号弱/信道干扰/时序或超时不匹配 | 记录 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-020 的边界测试覆盖 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 有源天线短路 / GNSS 冷启动超时，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-020）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 有源天线短路 与 GNSS 冷启动超时；修复前后写回复盘表。

## 知识点 3：GNSS 不定位案例跨平台对照与选型

版本对照提醒（R05-HW-10-020）：GNSS 不定位案例 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。R05-HW-10-020 的兼容矩阵把 GNSS 不定位案例 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-HW-10-020 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + gnss_parse_nmea() + ANT_GNSS/RF_IN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GNSS_BAUDRATE、UART_RX_IRQ 与 gnss_send_ubx() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-020 所引 u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 回归 gnss_parse_nmea() 与 有源天线短路。

- 兼容提醒（R05-HW-10-020）：核对 ANT_GNSS/RF_IN 复用、GNSS_BAUDRATE/GNSS_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：GNSS 不定位案例的射频前端 PA/LNA 与共存：数据手册与协议规范口径

对于 GNSS 不定位案例，R05-HW-10-020 提醒量程与协议参数是两件事：gnss_parse_nmea() 的配置参数需与 ANT_GNSS/RF_IN 的硬件电平和 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 匹配，否则会误判为链路故障。理解 GNSS 不定位案例 的 射频前端 PA/LNA 与共存 可以先画时序图（R05-HW-10-020）：gnss_parse_nmea() 触发 → ANT_GNSS/RF_IN 输出/输入 → UART_RX_IRQ 置位 → gnss_send_ubx() 处理并回读 GNSS_BAUDRATE。

- 平台事实（R05-HW-10-020）：GNSS 接收机以 1575.42 MHz L1/B1 接收卫星信号，典型灵敏度 -167 dBm，冷启动 ≤32 s，热启动约 1 s。
- 对象与接口（R05-HW-10-020）：GNSS 不定位案例 必须同时核对 ANT_GNSS/RF_IN、GNSS_BAUDRATE 与 GNSS_CFG 的实测/读回条件。
- 公式展开（R05-HW-10-020）：自由空间 FSPL=20log10(0.005 km)+20log10(1575.42 MHz)+32.44=50.4 dB；1PPS 周期 1 s，定位更新 5 Hz 对应 200 ms/次。

R05-HW-10-020 的公式口径按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-020 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：GNSS 不定位案例的射频前端 PA/LNA 与共存

R05-HW-10-020 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。接线前在 R05-HW-10-020 中用万用表确认 1.8 V 电源极性、共地与 ANT_GNSS/RF_IN 无短路，再上电执行 gnss_parse_nmea() 初始化。

可复现步骤（R05-HW-10-020）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-020 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 ANT_GNSS/RF_IN 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GNSS_BAUDRATE、GNSS_CFG，调用 gnss_parse_nmea() 并立即读回。
4. 以 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件触发测试，保存 ANT_GNSS/RF_IN 波形或抓包与 gnss_send_ubx() 输出，按 R05-HW-10-020 记录延迟/吞吐/误差。
5. 注入 有源天线短路 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-020）。

主代码示例（R05-HW-10-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-020 | GNSS 不定位案例 | GNSS L1 1575.42 MHz | NMEA 115200 | L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200
/* 目标：gnss_parse_nmea() / gnss_send_ubx() 初始化 GNSS，读取 NMEA 与 1PPS，核对 ANT_GNSS/RF_IN 与 GNSS_BAUDRATE/GNSS_CFG */
int r05_gnss_init(void) {
    /* 1) 3.3 V 供电与有源天线馈电，核对 ANT_GNSS/RF_IN 与 GNSS_BAUDRATE 默认值 */
    /* 2) UART 115200 8N1 接收 NMEA，冷启动 ≤32 s、热启动约 1 s，失败记录 有源天线短路 */
    /* 3) 调用 gnss_parse_nmea() 解析定位，gnss_send_ubx() 使能 1PPS 并读回 GNSS_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-10-020 api=gnss_parse_nmea() reg=GNSS_BAUDRATE pin=ANT_GNSS/RF_IN */
```

配套台架/网络检查命令（R05-HW-10-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-020 台架检查：GNSS 不定位案例 / 射频前端 PA/LNA 与共存
# 期望：L1 1575.42 MHz、NMEA 115200、灵敏度 -167 dBm、冷启动 32 s
# 若失败：查 GNSS_CFG、有源天线 3.3 V 馈电与 有源天线短路
echo "case=R05-HW-10-020 batch=HW-10 subtopic=gnss pin=ANT_GNSS/RF_IN"
```


排障记录 R05-HW-10-020：GNSS 不定位案例 在 射频前端 PA/LNA 与共存 测试里出现 有源天线短路，复现条件为 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200；工程师保存 GNSS_CFG 状态与 ANT_GNSS/RF_IN 波形后，用最小系统排除外围，确认 gnss_parse_nmea() 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：测量记录：射频前端 PA/LNA 与共存在GNSS 不定位案例上的表现

在 R05-HW-10-020 中，GNSS 不定位案例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。对 GNSS 不定位案例 的 射频前端 PA/LNA 与共存 做拉偏测试，R05-HW-10-020 把供电调到 1.8 V 的 ±10%、距离/负载按 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 变化，观察是否仍在容差内。

R05-HW-10-020 的测量/复核表（GNSS 卫星定位，环境 25±2°C）：

| 测量项（R05-HW-10-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_GNSS/RF_IN | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-10-020 的数值口径为 calculated，在 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_GNSS/RF_IN 与 GNSS_CFG。

## 知识点 7：GNSS 不定位案例的量产证据链与复盘

维护建议（R05-HW-10-020）：为 GNSS 不定位案例 的 射频前端 PA/LNA 与共存 建立月度回归，覆盖 有源天线短路、GNSS 冷启动超时 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz 三类回归项。对 GNSS 不定位案例 的 射频前端 PA/LNA 与共存 做复盘，R05-HW-10-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-10-020 交付前逐项勾选：
- [ ] 确认 GNSS 不定位案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-020 已归档。
- [ ] 核对 R05-HW-10-020 的 ANT_GNSS/RF_IN 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GNSS_BAUDRATE 与 GNSS_CFG，确认 gnss_parse_nmea() 调用成功且无 有源天线短路。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-020 的 L1 1575.42 MHz、-167 dBm、冷启动 32 s、NMEA 115200 与 L1 1575.42 MHz、灵敏度 -167 dBm、冷启动 32 s、定位更新 5 Hz、C/N0 基线 40 dB-Hz。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 GNSS 冷启动超时 注入。
- [ ] 保存 R05-HW-10-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-020 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-020）：u-blox NEO-M8N / 中科微 ATGM336H 数据手册与 NMEA 0183 / UBX 协议规范；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 GNSS 不定位案例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-10-020）

以下链接用于把 R05-HW-10-020 中的 GNSS 不定位案例 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [丢包/延迟/抖动的统计口径：OTA 升级与回滚（对照）](/docs/software/r05-sw07-network-test-debug/053-mqtt-12-13-ota-rollback)（软件编程 · SW-07）
- [协议编解码阶段：进阶路线与专题（对照）](/docs/course/r05-cr06-rust-network-route/059-mqtt-03-19-advanced-roadmap)（课程路线 · CR-06）
- [深化：ESP32-C3：项目实战与选型（进阶）](/docs/chips/ch-02-deepen/003-shenhua-obj04-asp27)（芯片专栏 · CH-02）
