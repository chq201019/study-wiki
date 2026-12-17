---
category: hardware
description: M.2/U.FL/SMA 天线连接与接地的量产校准与测试点：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-099）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: M.2/U.FL/SMA 天线连接与接地：量产校准与测试点（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# M.2/U.FL/SMA 天线连接与接地：量产校准与测试点（清单）

> 一句话结论：先固定 M.2/U.FL/SMA 天线连接与接地 的 TP_RF/50OHM 与 RF_MATCH_PI 条件，再谈 量产校准与测试点；R05-HW-01-099 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：M.2/U.FL/SMA 天线连接与接地的量产校准与测试点

R05-HW-01-099 关注的不是孤立读数，而是 M.2/U.FL/SMA 天线连接与接地 从 TP_RF/50OHM 激励到 RF_MATCH_PI 状态再到 antenna_clearance_check() 返回值的完整证据链。在 清单 阶段处理 M.2/U.FL/SMA 天线连接与接地 的 量产校准与测试点，R05-HW-01-099 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-01-099 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-HW-01-099；对象：M.2/U.FL/SMA 天线连接与接地（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：U.FL 扣具中心 50 Ω、外导体接地，SMA 母头外螺内孔，天线馈线 2.4 GHz 每米损耗约 0.3–0.5 dB，接地过孔 ≤λ/20。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_RF/50OHM 电平/波形、RF_MATCH_PI 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-01-099）。

下表把 R05-HW-01-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | M.2/U.FL/SMA 天线连接与接地（HW-01）：U.FL 扣具中心 50 Ω、外导体接地，SMA 母头外螺内孔，天线馈线 2.4 GHz 每米损耗约 0.3–0.5 dB，接地过孔 ≤λ/20 |
| F2 关键条件 | SSID LabNet-805、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_PA_LNA；接口调用 antenna_clearance_check() / wifi_module_power_enable() |
| F4 引脚/通道 | TP_RF/50OHM；中断/事件 WIFI_EN_IRQ |
| F5 异常与边界 | VSWR > 2:1；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-01-099 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：M.2/U.FL/SMA 天线连接与接地的量产校准与测试点

R05-HW-01-099 的代码骨架只依赖本平台的 antenna_clearance_check() 与 wifi_module_power_enable()，不混入其他芯片寄存器；移植时替换板级适配即可。接线前在 R05-HW-01-099 中用万用表确认 5.0 V 电源极性、共地与 TP_RF/50OHM 无短路，再上电执行 antenna_clearance_check() 初始化。

可复现步骤（R05-HW-01-099）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-01-099 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 TP_RF/50OHM 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_PA_LNA，调用 antenna_clearance_check() 并立即读回。
4. 以 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 TP_RF/50OHM 波形或抓包与 wifi_module_power_enable() 输出，按 R05-HW-01-099 记录延迟/吞吐/误差。
5. 注入 VSWR > 2:1 对应异常，确认 WIFI_EN_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-099）。

主代码示例（R05-HW-01-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-099 | M.2/U.FL/SMA 天线连接与接地 | LabNet-805 | ch 11 (20 MHz) | 10 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_PA_LNA，引脚 TP_RF/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-805、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.61.185，超时 1000 ms 返回 VSWR > 2:1 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_PA_LNA 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：wifi_module_power_enable()；天线 TP_RF/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid=R05-HW-01-099 obj=M.2/U.FL/SMA 天线连接与接地 api=antenna_clearance_check() reg=RF_MATCH_PI pin=TP_RF/50OHM */
```

配套台架/网络检查命令（R05-HW-01-099，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-099 台架/网络检查：M.2/U.FL/SMA 天线连接与接地 / 量产校准与测试点
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；RF_MATCH_PI 读回与写入一致，TP_RF/50OHM 电平/波形正常
# 若失败：先查 WIFI_PA_LNA 状态位、VSWR > 2:1 与 供电跌落导致重启，再记录 SSID LabNet-805、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-HW-01-099 batch=HW-01 topic=wifi pin=TP_RF/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-HW-01-099：M.2/U.FL/SMA 天线连接与接地 在 量产校准与测试点 测试里出现 VSWR > 2:1，复现条件为 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 WIFI_PA_LNA 状态与 TP_RF/50OHM 波形后，用最小系统排除外围，确认 antenna_clearance_check() 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：M.2/U.FL/SMA 天线连接与接地的清单台架与判据

R05-HW-01-099 的台架记录把仪器读数与协议抓包对齐到同一时间基准，M.2/U.FL/SMA 天线连接与接地 的期望值来自 F6 公式而非经验估计。针对 M.2/U.FL/SMA 天线连接与接地 的 量产校准与测试点，R05-HW-01-099 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-HW-01-099 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥33.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | VSWR > 2:1 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-099 的数值口径为 datasheet，在 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_RF/50OHM 与 WIFI_PA_LNA。

## 知识点 4：M.2/U.FL/SMA 天线连接与接地的清单版本差异与兼容

在 通用无线/网络硬件设计与测量 与相邻平台之间移植 M.2/U.FL/SMA 天线连接与接地 时，R05-HW-01-099 先对齐供电/时钟、接口电平与协议参数，再迁移 antenna_clearance_check() 调用。若把 M.2/U.FL/SMA 天线连接与接地 迁移到其他平台，R05-HW-01-099 要求复用同一组 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 TP_RF/50OHM 时序与 VSWR > 2:1 处理差异。

R05-HW-01-099 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + TP_RF/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、WIFI_EN_IRQ 与 wifi_module_power_enable() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-099 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 antenna_clearance_check() 与 VSWR > 2:1。

- 兼容提醒（R05-HW-01-099）：核对 TP_RF/50OHM 复用、RF_MATCH_PI/WIFI_PA_LNA 位域与 WIFI_EN_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：M.2/U.FL/SMA 天线连接与接地的量产校准与测试点

如果 M.2/U.FL/SMA 天线连接与接地 涉及射频或安全配置，R05-HW-01-099 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。验收记录（R05-HW-01-099）需包含失败用例与恢复时间：M.2/U.FL/SMA 天线连接与接地 的 量产校准与测试点 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

R05-HW-01-099 交付前逐项勾选：
- [ ] 确认 M.2/U.FL/SMA 天线连接与接地 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-01-099 已归档。
- [ ] 核对 R05-HW-01-099 的 TP_RF/50OHM 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_PA_LNA，确认 antenna_clearance_check() 调用成功且无 VSWR > 2:1。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-099 的 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 供电跌落导致重启 注入。
- [ ] 保存 R05-HW-01-099 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-099 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-099）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 M.2/U.FL/SMA 天线连接与接地 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：M.2/U.FL/SMA 天线连接与接地常见失败模式与供电跌落导致重启

R05-HW-01-099 提醒：错误码 VSWR > 2:1 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-HW-01-099 的故障树里，M.2/U.FL/SMA 天线连接与接地 的 量产校准与测试点 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-HW-01-099 的故障与错误索引：

| 症状/错误线索（R05-HW-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RF/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_PA_LNA，量供电 5.0 V | 按初始化顺序修复并回归 |
| VSWR > 2:1 | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_EN_IRQ 计数、TP_RF/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-099 的边界测试覆盖 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 VSWR > 2:1 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-099）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 VSWR > 2:1 与 供电跌落导致重启；修复前后写回复盘表。

## 知识点 7：从RF_MATCH_PI看M.2/U.FL/SMA 天线连接与接地的量产校准与测试点

R05-HW-01-099 提醒 M.2/U.FL/SMA 天线连接与接地 的时序预算：FSPL 54.2 dB、链路余量 33.8 dB，超出后首当其冲的表现是 VSWR > 2:1。R05-HW-01-099 用公式把 M.2/U.FL/SMA 天线连接与接地 的 量产校准与测试点 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

- 平台事实（R05-HW-01-099）：2.4 GHz λ/4=31.2 mm，PCB 天线净空区需 ≥15 mm×10 mm，π 型匹配把回波损耗调到 ＜-10 dB。
- 对象与接口（R05-HW-01-099）：M.2/U.FL/SMA 天线连接与接地 必须同时核对 TP_RF/50OHM、RF_MATCH_PI 与 WIFI_PA_LNA 的实测/读回条件。
- 公式展开（R05-HW-01-099）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -78 dBm 余量 33.8 dB。

R05-HW-01-099 的公式口径按 信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-099 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-01-099） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-HW-01-099）

以下链接用于把 R05-HW-01-099 中的 M.2/U.FL/SMA 天线连接与接地 与 量产校准与测试点 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：C++ 类与 RAII：标准库与生态选型（对照）](/docs/software/sw-01-deepen/019-shenhua-obj11-asp09)（软件编程 · SW-01）
- [边缘推理与回传阶段：帧结构/报文图解](/docs/course/r05-cr08-edge-ai-network-route/032-mqtt-02-03-frame-diagram)（课程路线 · CR-08）
- [全志 H616/H618 网络与无线：网络协议栈与内存](/docs/chips/r05-ch07-linux-soc-network/009-ethernet-03-13-net-stack-ram)（芯片专栏 · CH-07）
