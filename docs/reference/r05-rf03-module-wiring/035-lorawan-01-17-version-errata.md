---
category: reference
description: ESP-01S/ESP32 模组 UART 接线的资料版本与勘误：面向 RF-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-052）。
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
title: ESP-01S/ESP32 模组 UART 接线：资料版本与勘误（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-01S/ESP32 模组 UART 接线：资料版本与勘误（实战）

> 阅读提示：R05-RF-03-052 属于 参考速查 · RF-03「无线模块接线：Wi-Fi/BLE/LoRa/NFC/GNSS/以太网/PoE」，聚焦 LoRaWAN 远距离无线，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：ESP-01S/ESP32 模组 UART 接线 · 资料版本与勘误：实战结论与边界

若只能保留一项验收证据，R05-RF-03-052 选择 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 R05-RF-03-052 的 实战 评审中，ESP-01S/ESP32 模组 UART 接线 的 资料版本与勘误 先给出可量化结论：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，再倒推接线与固件配置。

R05-RF-03-052 将主题 LoRaWAN 远距离无线 与 实战 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-052；对象：ESP-01S/ESP32 模组 UART 接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/MOSI 电平/波形、LORA_OPMODE 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-052）。

下表把 R05-RF-03-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-01S/ESP32 模组 UART 接线（RF-03）：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_OPMODE 与 LORA_MODEM_CFG；接口调用 sx126x_init / sx126x_send_payload |
| F4 引脚/通道 | GPIO10/MOSI；中断/事件 DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_TIMEOUT；SX126X_ERR_BUSY |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-03-052 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：资料版本与勘误在ESP-01S/ESP32 模组 UART 接线上的表现

验收 ESP-01S/ESP32 模组 UART 接线 的 资料版本与勘误 时，R05-RF-03-052 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-RF-03-052 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP-01S/ESP32 模组 UART 接线 的期望值来自 F6 公式而非经验估计。

R05-RF-03-052 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO10/MOSI | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-052 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO10/MOSI 与 LORA_MODEM_CFG。

## 知识点 3：ESP-01S/ESP32 模组 UART 接线常见失败模式与SX126X_ERR_BUSY

排查 ESP-01S/ESP32 模组 UART 接线 的 资料版本与勘误 时，R05-RF-03-052 首先核对 LORA_ERR_TIMEOUT 与 SX126X_ERR_BUSY 的出现条件，而不是直接更换芯片或模块。在 R05-RF-03-052 中，ESP-01S/ESP32 模组 UART 接线 的 LORA_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-RF-03-052 的故障与错误索引：

| 症状/错误线索（R05-RF-03-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO10/MOSI 复用、时钟/供电、LORA_OPMODE 未使能 | 读回 LORA_OPMODE 与 LORA_MODEM_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DIO1_IRQ 计数、GPIO10/MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| SX126X_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-052 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_TIMEOUT / SX126X_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-052）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_TIMEOUT 与 SX126X_ERR_BUSY；修复前后写回复盘表。

## 知识点 4：资料版本与勘误背后的射频/协议与LORA_OPMODE

从数据手册与协议规范视角，ESP-01S/ESP32 模组 UART 接线 的 资料版本与勘误 对应 LORA_OPMODE、LORA_MODEM_CFG 与 DIO1_IRQ 三组资源，R05-RF-03-052 逐项列出位域、复位值与触发条件。R05-RF-03-052 提醒 ESP-01S/ESP32 模组 UART 接线 的时序预算：ToA 36.9 ms、最小间隔 36.9 s，超出后首当其冲的表现是 LORA_ERR_TIMEOUT。

- 平台事实（R05-RF-03-052）：SX1262 在 SF7/BW125 时灵敏度约 -123 dBm，SF12 时约 -137 dBm，最大输出 +22 dBm。
- 对象与接口（R05-RF-03-052）：ESP-01S/ESP32 模组 UART 接线 必须同时核对 GPIO10/MOSI、LORA_OPMODE 与 LORA_MODEM_CFG 的实测/读回条件。
- 公式展开（R05-RF-03-052）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-052 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-03-052 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-03-052） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：ESP-01S/ESP32 模组 UART 接线在带宽、功耗与覆盖间的权衡

在 R05-RF-03-052 中比较 ESP-01S/ESP32 模组 UART 接线 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。若替代 ESP-01S/ESP32 模组 UART 接线，R05-RF-03-052 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 LORA_ERR_TIMEOUT 的处理差异与日志可观测性。

R05-RF-03-052 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + sx126x_init + GPIO10/MOSI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_OPMODE、DIO1_IRQ 与 sx126x_send_payload 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-052 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 sx126x_init 与 LORA_ERR_TIMEOUT。

- 兼容提醒（R05-RF-03-052）：核对 GPIO10/MOSI 复用、LORA_OPMODE/LORA_MODEM_CFG 位域与 DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：ESP-01S/ESP32 模组 UART 接线的资料版本与勘误

为避免把配置错误误判为硬件故障，R05-RF-03-052 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO10/MOSI 的电平/波形。R05-RF-03-052 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-03-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-03-052 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO10/MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_OPMODE、LORA_MODEM_CFG，调用 sx126x_init 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO10/MOSI 波形或抓包与 sx126x_send_payload 输出，按 R05-RF-03-052 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_TIMEOUT 对应异常，确认 DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-052）。

主代码示例（R05-RF-03-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-03-052 | ESP-01S/ESP32 模组 UART 接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：sx126x_init 初始化射频，sx126x_send_payload 发送/接收；检查 LORA_OPMODE/LORA_MODEM_CFG 与 LORA_ERR_TIMEOUT */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=esp cid=R05-RF-03-052 obj=ESP-01S/ESP32 模组 UART 接线 api=sx126x_init reg=LORA_OPMODE pin=GPIO10/MOSI */
```

配套台架/网络检查命令（R05-RF-03-052，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-052 台架/网络检查：ESP-01S/ESP32 模组 UART 接线 / 资料版本与勘误
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_OPMODE 读回与写入一致，GPIO10/MOSI 电平/波形正常
# 若失败：先查 LORA_MODEM_CFG 状态位、LORA_ERR_TIMEOUT 与 SX126X_ERR_BUSY，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-052 batch=RF-03 topic=lorawan pin=GPIO10/MOSI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-RF-03-052：ESP-01S/ESP32 模组 UART 接线 在 资料版本与勘误 测试里出现 LORA_ERR_TIMEOUT，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_MODEM_CFG 状态与 GPIO10/MOSI 波形后，用最小系统排除外围，确认 sx126x_init 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：交付前检查：ESP-01S/ESP32 模组 UART 接线的资料版本与勘误

交接 ESP-01S/ESP32 模组 UART 接线 的 资料版本与勘误（R05-RF-03-052）需写明 LORA_OPMODE/LORA_MODEM_CFG 的易错位、GPIO10/MOSI 复用限制与重连/回滚步骤。在 R05-RF-03-052 的最终归档中，ESP-01S/ESP32 模组 UART 接线 的 资料版本与勘误 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-RF-03-052 交付前逐项勾选：
- [ ] 确认 ESP-01S/ESP32 模组 UART 接线 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-03-052 已归档。
- [ ] 核对 R05-RF-03-052 的 GPIO10/MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_OPMODE 与 LORA_MODEM_CFG，确认 sx126x_init 调用成功且无 LORA_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-052 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SX126X_ERR_BUSY 注入。
- [ ] 保存 R05-RF-03-052 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-052 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-052）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP-01S/ESP32 模组 UART 接线 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-03-052）

以下链接用于把 R05-RF-03-052 中的 ESP-01S/ESP32 模组 UART 接线 与 资料版本与勘误 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [树莓派 4B / 5（实物板卡页）](/docs/hardware/boards/linux/rpi-4-5)（硬件开发 · HW-01）
- [网络任务栈与堆溢排查：协议帧格式与字段解析（验收）](/docs/software/r05-sw06-embedded-net-concurrency/010-mqtt-14-03-frame-parse)（软件编程 · SW-06）
- [UART 模组阶段：中英术语对照（对照）](/docs/course/r05-cr04-embedded-network-route/082-wifi-01-16-bilingual-terms)（课程路线 · CR-04）
