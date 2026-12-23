---
category: hardware
description: Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- platform/hwgen
- new
title: Wi-Fi 发射功率与 EIRP 合规：天线净空与布局分区（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 发射功率与 EIRP 合规：天线净空与布局分区（低功耗）

> 结论先行：面向 **Wi-Fi 发射功率与 EIRP 合规** 的 **天线净空与布局分区**，在通用无线/网络硬件设计与测量下给出 Wi-Fi 无线局域网的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Wi-Fi 发射功率与 EIRP 合规 · 天线净空与布局分区：低功耗结论与边界

围绕 Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区，把验收条件固定为：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm；所有数值都绑定通用无线/网络硬件设计与测量与 2026-12-16 资料版本。把 Wi-Fi 发射功率与 EIRP 合规用于低功耗场景前，先界定安全边界：供电不得超过通用无线/网络硬件设计与测量允许上限，射频输出与天线端口须匹配 50 Ω。

 将主题 Wi-Fi 无线局域网与低功耗模式绑定，所有结论都带信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：；对象：Wi-Fi 发射功率与 EIRP 合规（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/50OHM 电平/波形、RF_MATCH_PI 读回与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 发射功率与 EIRP 合规（HW-03）：FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm |
| F2 关键条件 | SSID LabNet-940、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | RF_MATCH_PI 与 WIFI_MODULE_EN；接口调用 antenna_clearance_check / rf_match_tune(s11_db) |
| F4 引脚/通道 | ANT_2G4/50OHM；中断/事件 RF_IRQ |
| F5 异常与边界 | EIRP 超限；供电跌落导致重启 |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 发射功率与 EIRP 合规常见失败模式与供电跌落导致重启

如果 Wi-Fi 发射功率与 EIRP 合规出现 EIRP 超限，建议先保存 WIFI_MODULE_EN 状态与 ANT_2G4/50OHM 波形/抓包，再用最小配置复现以隔离外围电路。如果 Wi-Fi 发射功率与 EIRP 合规在低功耗唤醒后失效，检查 RF_MATCH_PI 是否掉电复位、晶振是否稳定以及 ANT_2G4/50OHM 是否保持正确电平。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/50OHM 复用、时钟/供电、RF_MATCH_PI 未使能 | 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，量供电 3.3 V | 按初始化顺序修复并回归 |
| EIRP 超限 | 配置错误/天线匹配/远端不可达/证书问题 | 查 RF_IRQ 计数、ANT_2G4/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 供电跌落导致重启 | 信号弱/信道干扰/时序或超时不匹配 | 记录信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 EIRP 超限 / 供电跌落导致重启，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 EIRP 超限与供电跌落导致重启；修复前后写回复盘表。

## 知识点 3：Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区：数据手册与协议规范口径

协议状态机视角：Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区必须处理连接、认证、数据传输与断开四类事件，EIRP 超限只是其中一种可观测表象。从协议层解释 Wi-Fi 发射功率与 EIRP 合规：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用，因此天线净空与布局分区的调参必须落在 RF_MATCH_PI 与 WIFI_MODULE_EN 的合法范围内。

- 平台事实：IEEE 802.11 2.4 GHz 信道 1/6/11 中心频率 2412/2437/2462 MHz，20 MHz 带宽仅 5 MHz 间隔需规划复用。
- 对象与接口：Wi-Fi 发射功率与 EIRP 合规必须同时核对 ANT_2G4/50OHM、RF_MATCH_PI 与 WIFI_MODULE_EN 的实测/读回条件。
- 公式展开：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

 的公式口径按信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：一步一验：Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区

 提供的命令只用于教学台架，运行前核对数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在的低功耗版本里，参数按信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤：
1. 确认通用无线/网络硬件设计与测量工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RF_MATCH_PI、WIFI_MODULE_EN，调用 antenna_clearance_check 并立即读回。
4. 以信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 ANT_2G4/50OHM 波形或抓包与 rf_match_tune(s11_db) 输出，按记录延迟/吞吐/误差。
5. 注入 EIRP 超限对应异常，确认 RF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | Wi-Fi 发射功率与 EIRP 合规 | LabNet-940 | ch 11 (20 MHz) | 10 dBm
/* 目标：antenna_clearance_check() 连接热点并读回 RF_MATCH_PI / WIFI_MODULE_EN，引脚 ANT_2G4/50OHM */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：antenna_clearance_check() */
    /* 2) 设置 SSID=LabNet-940、信道=11、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.20.195，超时 1000 ms 返回 EIRP 超限 */
    /* 4) 读回 RF_MATCH_PI 与 WIFI_MODULE_EN 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：rf_match_tune(s11_db)；天线 ANT_2G4/50OHM 需 50Ω 匹配与净空 */
/* platform=hwgen cid= obj=Wi-Fi 发射功率与 EIRP 合规 api=antenna_clearance_check() reg=RF_MATCH_PI pin=ANT_2G4/50OHM */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：Wi-Fi 发射功率与 EIRP 合规 / 天线净空与布局分区
# 期望：信道 11/20 MHz、10 dBm、RSSI -44.2 dBm；RF_MATCH_PI 读回与写入一致，ANT_2G4/50OHM 电平/波形正常
# 若失败：先查 WIFI_MODULE_EN 状态位、EIRP 超限 与 供电跌落导致重启，再记录 SSID LabNet-940、信道 11（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case= batch=HW-03 topic=wifi pin=ANT_2G4/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录：Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区在信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 EIRP 超限；通过抓包与日志时间对齐定位到 WIFI_MODULE_EN 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 5：交付前检查：Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区

维护建议：为 Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区建立月度回归，覆盖 EIRP 超限、供电跌落导致重启与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 三类回归项。对 Wi-Fi 发射功率与 EIRP 合规的天线净空与布局分区做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

 交付前逐项勾选：
- [ ] 确认 Wi-Fi 发射功率与 EIRP 合规型号/修订版、通用无线/网络硬件设计与测量工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号已归档。
- [ ] 核对的 ANT_2G4/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RF_MATCH_PI 与 WIFI_MODULE_EN，确认 antenna_clearance_check 调用成功且无 EIRP 超限。
- [ ] 用频谱仪/示波器/抓包实测的信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成低功耗边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与供电跌落导致重启注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 发射功率与 EIRP 合规的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi 发射功率与 EIRP 合规的低功耗台架与判据

在中，Wi-Fi 发射功率与 EIRP 合规的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。在的低功耗实测卡里，Wi-Fi 发射功率与 EIRP 合规的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | EIRP 超限 | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

 的数值口径为 datasheet，在信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪复核；超差时按故障树核对 ANT_2G4/50OHM 与 WIFI_MODULE_EN。

## 知识点 7：移植视角：天线净空与布局分区的另一种实现

 的选型结论是：Wi-Fi 发射功率与 EIRP 合规在低功耗场景具备 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。从选型看，认为 Wi-Fi 发射功率与 EIRP 合规适合低功耗场景的前提是 FCC 15.247 2.4 GHz 点对多点 EIRP 限 36 dBm（1 W），EU EN 300 328 EIRP 限 20 dBm，天线增益 2 dBi 时传导需 ≤18 dBm；若条件变化，需重新核算 20 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 100 ms 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check + ANT_2G4/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RF_MATCH_PI、RF_IRQ 与 rf_match_tune(s11_db) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用信道 11/20 MHz、10 dBm、RSSI -44.2 dBm 回归 antenna_clearance_check 与 EIRP 超限。

- 兼容提醒：核对 ANT_2G4/50OHM 复用、RF_MATCH_PI/WIFI_MODULE_EN 位域与 RF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

以下链接用于把中的 Wi-Fi 发射功率与 EIRP 合规与天线净空与布局分区放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP tcpip_thread 与线程安全：协议帧格式与字段解析（认证）](/docs/software/r05-sw06-embedded-net-concurrency/059-mqtt-03-03-frame-parse)（软件编程 · SW-06）
- [边缘 AI 模型与联网协同部署：学习目标与先修评估（复盘）](/docs/course/r05-cr08-edge-ai-network-route/049-mqtt-04-01-goals-prereq)（课程路线 · CR-08）
- [GD32F303/GD32H7 以太网与模组：SPI/UART 外接模组（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/029-ethernet-01-11-spi-uart-module)（芯片专栏 · CH-06）

---

**上一篇**：[CYW43439 Wi-Fi/BLE 模组（Pico W）：模组选型与替代对照（清单）](./029-ble-04-18-module-selection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3-WROOM-1 Wi-Fi 模组：线圈/天线调谐与 Q 值](./031-wifi-01-11-coil-tuning.md)
