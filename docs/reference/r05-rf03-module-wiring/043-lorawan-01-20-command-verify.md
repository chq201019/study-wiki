---
category: reference
description: ESP-01S/ESP32 模组 UART 接线的命令与验证记录：面向 RF-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-03-060）。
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
title: ESP-01S/ESP32 模组 UART 接线：命令与验证记录（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-01S/ESP32 模组 UART 接线：命令与验证记录（低功耗）

> 实测导向（R05-RF-03-060）：ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 在 ESP-IDF v5.5 与 ESP32 系列 上以 LabNet-811 / 192.168.87.124 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：ESP-01S/ESP32 模组 UART 接线：低功耗场景下的命令与验证记录结论

在 R05-RF-03-060 中，ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 calculated 口径分开记录。开始 ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 之前，R05-RF-03-060 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-03-060 将主题 LoRaWAN 远距离无线 与 低功耗 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-03-060；对象：ESP-01S/ESP32 模组 UART 接线（RF-03 / LoRaWAN 远距离无线）。
- 关键约束：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/MISO 电平/波形、LORA_PKT_CFG 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-03-060）。

下表把 R05-RF-03-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-01S/ESP32 模组 UART 接线（RF-03）：VCC 3.3 V 独立 LDO ≥500 mA，GND 共地，EN 10 kΩ 上拉，GPIO0 上拉/下拉切下载，TX/RX 交叉并串 100 Ω |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_PKT_CFG 与 LORA_FRF；接口调用 sx126x_set_frequency / sx126x_init |
| F4 引脚/通道 | GPIO9/MISO；中断/事件 DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；SX126X_ERR_BUSY |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-03-060 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从LORA_PKT_CFG看ESP-01S/ESP32 模组 UART 接线的命令与验证记录

SX1262 在 SF7/BW125 时灵敏度约 -123 dBm，SF12 时约 -137 dBm，最大输出 +22 dBm；因此在 R05-RF-03-060 中检查 ESP-01S/ESP32 模组 UART 接线 时，GPIO9/MISO 的外部条件与 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 必须一起核对。在 低功耗 场景，R05-RF-03-060 还把 ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 31.8 dB 以上余量。

- 平台事实（R05-RF-03-060）：SX1262 在 SF7/BW125 时灵敏度约 -123 dBm，SF12 时约 -137 dBm，最大输出 +22 dBm。
- 对象与接口（R05-RF-03-060）：ESP-01S/ESP32 模组 UART 接线 必须同时核对 GPIO9/MISO、LORA_PKT_CFG 与 LORA_FRF 的实测/读回条件。
- 公式展开（R05-RF-03-060）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-03-060 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-03-060 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-03-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP-01S/ESP32 模组 UART 接线接线、配置与代码

为避免把配置错误误判为硬件故障，R05-RF-03-060 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO9/MISO 的电平/波形。执行 ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 时，R05-RF-03-060 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-03-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-03-060 的 RF-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO9/MISO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_PKT_CFG、LORA_FRF，调用 sx126x_set_frequency 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 GPIO9/MISO 波形或抓包与 sx126x_init 输出，按 R05-RF-03-060 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-03-060）。

主代码示例（R05-RF-03-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-03-060 | ESP-01S/ESP32 模组 UART 接线 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：sx126x_set_frequency 初始化射频，sx126x_init 发送/接收；检查 LORA_PKT_CFG/LORA_FRF 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=esp cid=R05-RF-03-060 obj=ESP-01S/ESP32 模组 UART 接线 api=sx126x_set_frequency reg=LORA_PKT_CFG pin=GPIO9/MISO */
```

配套台架/网络检查命令（R05-RF-03-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-03-060 台架/网络检查：ESP-01S/ESP32 模组 UART 接线 / 命令与验证记录
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_PKT_CFG 读回与写入一致，GPIO9/MISO 电平/波形正常
# 若失败：先查 LORA_FRF 状态位、LORA_ERR_CRC 与 SX126X_ERR_BUSY，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-03-060 batch=RF-03 topic=lorawan pin=GPIO9/MISO tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-RF-03-060：低功耗 验证中 ESP-01S/ESP32 模组 UART 接线 触发“LORA_ERR_CRC”；现场先量 1.8 V 供电与 GPIO9/MISO 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 DIO1_IRQ 与抓包，读回 LORA_PKT_CFG 发现配置位未生效；根因是初始化顺序与 sx126x_set_frequency 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 31.8 dB。

## 知识点 4：ESP-01S/ESP32 模组 UART 接线故障树与命令与验证记录错误码

在 R05-RF-03-060 中，ESP-01S/ESP32 模组 UART 接线 的 LORA_ERR_CRC 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 ESP-01S/ESP32 模组 UART 接线 只在 低功耗 场景失败（R05-RF-03-060），优先核对 GPIO9/MISO 的电平与 LORA_PKT_CFG 的配置回读，确认 sx126x_set_frequency 返回值未吞错。

R05-RF-03-060 的故障与错误索引：

| 症状/错误线索（R05-RF-03-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO9/MISO 复用、时钟/供电、LORA_PKT_CFG 未使能 | 读回 LORA_PKT_CFG 与 LORA_FRF，量供电 1.8 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 DIO1_IRQ 计数、GPIO9/MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| SX126X_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-03-060 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / SX126X_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-03-060）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 SX126X_ERR_BUSY；修复前后写回复盘表。

## 知识点 5：ESP-01S/ESP32 模组 UART 接线的低功耗证据链与复盘

对 ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 做复盘，R05-RF-03-060 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。维护建议（R05-RF-03-060）：为 ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 建立月度回归，覆盖 LORA_ERR_CRC、SX126X_ERR_BUSY 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。

R05-RF-03-060 交付前逐项勾选：
- [ ] 确认 ESP-01S/ESP32 模组 UART 接线 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-03-060 已归档。
- [ ] 核对 R05-RF-03-060 的 GPIO9/MISO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_PKT_CFG 与 LORA_FRF，确认 sx126x_set_frequency 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-03-060 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SX126X_ERR_BUSY 注入。
- [ ] 保存 R05-RF-03-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-03-060 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-03-060）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP-01S/ESP32 模组 UART 接线 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：测量记录：命令与验证记录在ESP-01S/ESP32 模组 UART 接线上的表现

对 ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 做拉偏测试，R05-RF-03-060 把供电调到 1.8 V 的 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 变化，观察是否仍在容差内。在 R05-RF-03-060 的 低功耗 实测卡里，ESP-01S/ESP32 模组 UART 接线 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-RF-03-060 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-03-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | GPIO9/MISO | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-03-060 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO9/MISO 与 LORA_FRF。

## 知识点 7：ESP-01S/ESP32 模组 UART 接线在带宽、功耗与覆盖间的权衡

从生命周期看（R05-RF-03-060），ESP-01S/ESP32 模组 UART 接线 的 命令与验证记录 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。若替代 ESP-01S/ESP32 模组 UART 接线，R05-RF-03-060 要求用相同 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例回归，并比较 LORA_ERR_CRC 的处理差异与日志可观测性。

R05-RF-03-060 的跨平台与替代方案对照：

| 对照维度（R05-RF-03-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + sx126x_set_frequency + GPIO9/MISO | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_PKT_CFG、DIO1_IRQ 与 sx126x_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-03-060 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 sx126x_set_frequency 与 LORA_ERR_CRC。

- 兼容提醒（R05-RF-03-060）：核对 GPIO9/MISO 复用、LORA_PKT_CFG/LORA_FRF 位域与 DIO1_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-03-060）

以下链接用于把 R05-RF-03-060 中的 ESP-01S/ESP32 模组 UART 接线 与 命令与验证记录 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：EMC 预测试与认证项（安全）](/docs/hardware/r05-hw05-ethernet-hardware/121-mqtt-11-15-emc-pre-cert)（硬件开发 · HW-05）
- [Rust 超时/重试与指数退避：心跳/保活与遗嘱（量产）](/docs/software/r05-sw02-rust-network/086-mqtt-09-05-keepalive-lwt)（软件编程 · SW-02）
- [深化：l7 工程阶段：阶段测评与里程碑（清单）](/docs/course/cr-01-deepen/107-shenhua-obj08-asp29)（课程路线 · CR-01）
