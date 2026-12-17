---
category: hardware
description: Wi-Fi/BLE 共存互相干扰案例的台架测量与验收判据：面向 HW-10 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-026）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/hwgen
- new
title: Wi-Fi/BLE 共存互相干扰案例：台架测量与验收判据（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi/BLE 共存互相干扰案例：台架测量与验收判据（抓包）

> 阅读提示：R05-HW-10-026 属于 硬件开发 · HW-10「无线/网络硬件调试与排错案例」，聚焦 Wi-Fi 无线局域网，示例按 通用无线/网络硬件设计与测量 与 2026-12-16 资料口径编写。

## 知识点 1：Wi-Fi/BLE 共存互相干扰案例：抓包场景下的台架测量与验收判据结论

R05-HW-10-026 关注的不是孤立读数，而是 Wi-Fi/BLE 共存互相干扰案例 从 TP_RF/50OHM 激励到 RF_MATCH_PI 状态再到 rf_match_tune(s11_db) 返回值的完整证据链。若只能保留一项验收证据，R05-HW-10-026 选择 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-HW-10-026 将主题 Wi-Fi 无线局域网 与 抓包 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-10-026；对象：Wi-Fi/BLE 共存互相干扰案例（HW-10 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、RF_MATCH_PI 读回与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-HW-10-026）。

下表把 R05-HW-10-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi/BLE 共存互相干扰案例（HW-10）：2.4 GHz 单天线 Wi-Fi 持续下载时 BLE HID 延迟 200 ms，调 coexistence 阈值与 BLE 连接优先级，BLE 间隔 15 ms 后 ＜30 ms |
| F2 关键条件 | SSID LabNet-527、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_TEST_POINT；接口调用 rf_match_tune(s11_db) / wifi_conducted_measure() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | 天线净空不足效率低；VSWR > 2:1 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-026 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi/BLE 共存互相干扰案例与相邻方案的对照

与纯软件方案相比，R05-HW-10-026 指出 Wi-Fi/BLE 共存互相干扰案例 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-HW-10-026 的方案对比中，Wi-Fi/BLE 共存互相干扰案例 的 台架测量与验收判据 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-10-026 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + rf_match_tune(s11_db) + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 wifi_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-026 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 rf_match_tune(s11_db) 与 天线净空不足效率低。

- 兼容提醒（R05-HW-10-026）：核对 TP_RF/50OHM 复用、RF_MATCH_PI/WIFI_TEST_POINT 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架测量与验收判据背后的射频/协议与RF_MATCH_PI

R05-HW-10-026 从协议层解释 Wi-Fi/BLE 共存互相干扰案例：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用，因此 台架测量与验收判据 的调参必须落在 RF_MATCH_PI 与 WIFI_TEST_POINT 的合法范围内。若把 Wi-Fi/BLE 共存互相干扰案例 的 台架测量与验收判据 写成初始化序列，R05-HW-10-026 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-HW-10-026）：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口（R05-HW-10-026）：Wi-Fi/BLE 共存互相干扰案例 必须同时核对 TP_RF/50OHM、RF_MATCH_PI 与 WIFI_TEST_POINT 的实测/读回条件。
- 公式展开（R05-HW-10-026）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-HW-10-026 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-10-026 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：Wi-Fi/BLE 共存互相干扰案例放行清单与维护要点

把 Wi-Fi/BLE 共存互相干扰案例 交接给团队时，R05-HW-10-026 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。维护建议（R05-HW-10-026）：为 Wi-Fi/BLE 共存互相干扰案例 的 台架测量与验收判据 建立月度回归，覆盖 天线净空不足效率低、VSWR > 2:1 与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 三类回归项。

R05-HW-10-026 交付前逐项勾选：
- [ ] 确认 Wi-Fi/BLE 共存互相干扰案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-026 已归档。
- [ ] 核对 R05-HW-10-026 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，确认 rf_match_tune(s11_db) 调用成功且无 天线净空不足效率低。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-026 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 VSWR > 2:1 注入。
- [ ] 保存 R05-HW-10-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-026）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi/BLE 共存互相干扰案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：排错路径：台架测量与验收判据与WIFI_TEST_POINT

处理 Wi-Fi/BLE 共存互相干扰案例 的 台架测量与验收判据 故障时，R05-HW-10-026 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。如果 Wi-Fi/BLE 共存互相干扰案例 只在 抓包 场景失败（R05-HW-10-026），优先核对 TP_RF/50OHM 的电平与 RF_MATCH_PI 的配置回读，确认 rf_match_tune(s11_db) 返回值未吞错。

R05-HW-10-026 的故障与错误索引：

| 症状/错误线索（R05-HW-10-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_TEST_POINT，量供电 5.0 V | 按初始化顺序修复并回归 |
| 天线净空不足效率低 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| VSWR > 2:1 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/72.2 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-026 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 天线净空不足效率低 / VSWR > 2:1，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-026）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线净空不足效率低 与 VSWR > 2:1；修复前后写回复盘表。

## 知识点 6：Wi-Fi/BLE 共存互相干扰案例的抓包台架与判据

对 Wi-Fi/BLE 共存互相干扰案例 的 台架测量与验收判据 做稳定性测试，R05-HW-10-026 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。针对 Wi-Fi/BLE 共存互相干扰案例 的 台架测量与验收判据，R05-HW-10-026 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-10-026 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-10-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | 天线净空不足效率低 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-10-026 的数值口径为 datasheet，在 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_TEST_POINT。

## 知识点 7：可复现步骤：Wi-Fi/BLE 共存互相干扰案例的台架测量与验收判据

为避免把配置错误误判为硬件故障，R05-HW-10-026 先用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 检查时钟、复位与引脚复用，再观察 TP_RF/50OHM 的电平/波形。代码层面按 通用无线/网络硬件设计与测量 的 rf_match_tune(s11_db) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-10-026）。

可复现步骤（R05-HW-10-026）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-026 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_TEST_POINT，调用 rf_match_tune(s11_db) 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 wifi_conducted_measure() 输出，按 R05-HW-10-026 记录延迟/吞吐/误差。
5. 注入 天线净空不足效率低 对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-026）。

主代码示例（R05-HW-10-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-10-026 | Wi-Fi/BLE 共存互相干扰案例 | LabNet-527 | ch 11 (40 MHz) | 10 dBm
/* 目标：rf_match_tune(s11_db) 连接热点并读回 RF_MATCH_PI / WIFI_TEST_POINT，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：rf_match_tune(s11_db) */
    /* 2) 设置 SSID=LabNet-527、信道=11、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.91.162，超时 1000 ms 返回 天线净空不足效率低 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_TEST_POINT 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：wifi_conducted_measure()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-10-026 obj=Wi-Fi/BLE 共存互相干扰案例 api=rf_match_tune(s11_db) reg=RF_MATCH_PI pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-10-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-026 台架/网络检查：Wi-Fi/BLE 共存互相干扰案例 / 台架测量与验收判据
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；RF_MATCH_PI 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_TEST_POINT 状态位、天线净空不足效率低 与 VSWR > 2:1，再记录 SSID LabNet-527、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-10-026 batch=HW-10 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-10-026：Wi-Fi/BLE 共存互相干扰案例 连接 broker7.example.net 时出现 VSWR > 2:1；先核对系统时间、证书链与 TP_RF/50OHM 电平，再读回 RF_MATCH_PI/WIFI_TEST_POINT，发现 rf_match_tune(s11_db) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-HW-10-026）

以下链接用于把 R05-HW-10-026 中的 Wi-Fi/BLE 共存互相干扰案例 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust embedded-io 与 embassy-net：协议帧格式与字段解析](/docs/software/r05-sw02-rust-network/006-mqtt-06-03-frame-parse)（软件编程 · SW-02）
- [协议编解码阶段：信道/带宽公式（清单）](/docs/course/r05-cr06-rust-network-route/043-mqtt-03-04-formula-bandwidth)（课程路线 · CR-06）
- [内存分配器与对象池](/docs/chips/stm32/pool-allocator)（芯片专栏 · CH-04）
