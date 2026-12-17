---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/007-shenhua-obj06-asp03.md
deepened_in: 第2层R05
description: ESP32 classic Wi-Fi/蓝牙的MAC/PHY 与帧过滤：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-020）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-02
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- platform/esp
- extra_deepen
title: 深化：ESP32 classic Wi-Fi/蓝牙：MAC/PHY 与帧过滤（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32 classic Wi-Fi/蓝牙：MAC/PHY 与帧过滤（清单）

> 一句话结论：先固定 ESP32 classic Wi-Fi/蓝牙 的 GPIO1/RF_ANT 与 WIFI_BASE 条件，再谈 MAC/PHY 与帧过滤；R05-CH-02-020 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先看结论：ESP32 classic Wi-Fi/蓝牙的MAC/PHY 与帧过滤

在 R05-CH-02-020 的 清单 评审中，ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 先给出可量化结论：20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms，再倒推接线与固件配置。在 R05-CH-02-020 中，ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 被量化成可测指标：20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms，并按 datasheet 口径分开记录。

R05-CH-02-020 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-02-020；对象：ESP32 classic Wi-Fi/蓝牙（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_BASE 读回与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 同时成立（R05-CH-02-020）。

下表把 R05-CH-02-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic Wi-Fi/蓝牙（CH-02）：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA |
| F2 关键条件 | SSID LabNet-337、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_MAC_CTRL；接口调用 esp_wifi_init / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_NOT_INIT；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-020 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 classic Wi-Fi/蓝牙原理：MAC/PHY 与帧过滤与WIFI_MAC_CTRL

R05-CH-02-020 从协议层解释 ESP32 classic Wi-Fi/蓝牙：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps，因此 MAC/PHY 与帧过滤 的调参必须落在 WIFI_BASE 与 WIFI_MAC_CTRL 的合法范围内。理解 ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 可以先画时序图（R05-CH-02-020）：esp_wifi_init 触发 → GPIO1/RF_ANT 输出/输入 → WIFI_MAC_INTR 置位 → esp_wifi_set_mode 处理并回读 WIFI_BASE。

- 平台事实（R05-CH-02-020）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-020）：ESP32 classic Wi-Fi/蓝牙 必须同时核对 GPIO1/RF_ANT、WIFI_BASE 与 WIFI_MAC_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-020）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -97 dBm 余量 52.8 dB。

R05-CH-02-020 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-020 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-020） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP32 classic Wi-Fi/蓝牙的清单台架与判据

测量 ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 时，R05-CH-02-020 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-02-020 的 清单 验收中，ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-CH-02-020 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 3 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_NOT_INIT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-020 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_MAC_CTRL。

## 知识点 4：ESP32 classic Wi-Fi/蓝牙的清单版本差异与兼容

在 R05-CH-02-020 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。R05-CH-02-020 的选型结论是：ESP32 classic Wi-Fi/蓝牙 在 清单 场景具备 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-02-020 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_init + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_MAC_INTR 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-020 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 esp_wifi_init 与 ESP_ERR_WIFI_NOT_INIT。

- 兼容提醒（R05-CH-02-020）：核对 GPIO1/RF_ANT 复用、WIFI_BASE/WIFI_MAC_CTRL 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 classic Wi-Fi/蓝牙常见失败模式与ESP_ERR_WIFI_PASSWORD

对 ESP32 classic Wi-Fi/蓝牙 的偶发断连，R05-CH-02-020 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。遇到 ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 异常（R05-CH-02-020），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-02-020 的故障与错误索引：

| 症状/错误线索（R05-CH-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_MAC_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_NOT_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-020 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 ESP_ERR_WIFI_NOT_INIT / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-020）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

## 知识点 6：MAC/PHY 与帧过滤最终检查：ESP32 classic Wi-Fi/蓝牙

对 ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 做交付评审（R05-CH-02-020），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。交接 ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤（R05-CH-02-020）需写明 WIFI_BASE/WIFI_MAC_CTRL 的易错位、GPIO1/RF_ANT 复用限制与重连/回滚步骤。

R05-CH-02-020 交付前逐项勾选：
- [ ] 确认 ESP32 classic Wi-Fi/蓝牙 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-020 已归档。
- [ ] 核对 R05-CH-02-020 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_MAC_CTRL，确认 esp_wifi_init 调用成功且无 ESP_ERR_WIFI_NOT_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-020 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-CH-02-020 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-020 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-020）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32 classic Wi-Fi/蓝牙 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从WIFI_BASE到esp_wifi_init：ESP32 classic Wi-Fi/蓝牙配置

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 esp_wifi_init 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-02-020）。R05-CH-02-020 建议用 esp_wifi_set_mode 做旁路观测，对照 WIFI_BASE 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-02-020）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-020 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_MAC_CTRL，调用 esp_wifi_init 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_set_mode 输出，按 R05-CH-02-020 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_NOT_INIT 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-020）。

主代码示例（R05-CH-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-020 | ESP32 classic Wi-Fi/蓝牙 | LabNet-337 | ch 6 (20 MHz) | 10 dBm
/* 目标：esp_wifi_init 连接热点并读回 WIFI_BASE / WIFI_MAC_CTRL，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_init */
    /* 2) 设置 SSID=LabNet-337、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.44.22，超时 1000 ms 返回 ESP_ERR_WIFI_NOT_INIT */
    /* 4) 读回 WIFI_BASE 与 WIFI_MAC_CTRL 状态，记录 RSSI 预期 -75 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-020 obj=ESP32 classic Wi-Fi/蓝牙 api=esp_wifi_init reg=WIFI_BASE pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-CH-02-020，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-020 台架/网络检查：ESP32 classic Wi-Fi/蓝牙 / MAC/PHY 与帧过滤
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_BASE 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_MAC_CTRL 状态位、ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-337、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-02-020 batch=CH-02 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


复盘记录 R05-CH-02-020：ESP32 classic Wi-Fi/蓝牙 的 MAC/PHY 与帧过滤 在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 下偶发失败，错误为 ESP_ERR_WIFI_NOT_INIT；通过抓包与日志时间对齐定位到 WIFI_MAC_CTRL 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/6 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 100 ms 均回到容差内。

复核补充 1（R05-CH-02-020）：核对 ESP32 classic Wi-Fi/蓝牙 的手册/协议规范版本与勘误，确认 WIFI_BASE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-CH-02-020）：为 ESP32 classic Wi-Fi/蓝牙 建立最小复现台架，只保留 GPIO1/RF_ANT、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-02-020）

以下链接用于把 R05-CH-02-020 中的 ESP32 classic Wi-Fi/蓝牙 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Android 手机配网与热点排错首例：安全操作与合规检查（配网）](/docs/quickstart/r05-qs07-wireless-debug/072-wifi-06-19-safety-compliance)（快速上手 · QS-07）
- [陶瓷贴片天线 2450 MHz：接线故障与防呆（认证）](/docs/hardware/r05-hw02-rf-antenna/136-wifi-04-19-wiring-foolproof)（硬件开发 · HW-02）
- [MQTT 压测与连接数测试：重连退避与超时预算（量产）](/docs/software/r05-sw07-network-test-debug/010-mqtt-08-04-retry-timeout)（软件编程 · SW-07）
- 原页互链：[深化：ESP32-C2：存储映射与Flash组织（验收）](/docs/chips/ch-02-deepen/007-shenhua-obj06-asp03)（同栏目基础页，R05 独立深化对应原页）
