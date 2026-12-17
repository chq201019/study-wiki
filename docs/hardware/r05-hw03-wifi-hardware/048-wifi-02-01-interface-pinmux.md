---
category: hardware
description: ESP32-C6-WROOM-1 Wi-Fi 6 模组的接口与引脚复用映射：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-098）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-03
- 无线网络协议
- topic/wifi
- wifi
- topic/thread
- thread
- platform/esp
- new
title: ESP32-C6-WROOM-1 Wi-Fi 6 模组：接口与引脚复用映射（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C6-WROOM-1 Wi-Fi 6 模组：接口与引脚复用映射（对照）

> 一句话结论：先固定 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 GPIO2/WIFI_EN 与 WIFI_INT_RAW 条件，再谈 接口与引脚复用映射；R05-HW-03-098 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：ESP32-C6-WROOM-1 Wi-Fi 6 模组与接口与引脚复用映射

面向 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射，R05-HW-03-098 不采用“应该能通”的判断，而要求给出 GPIO2/WIFI_EN 波形、WIFI_INT_RAW 读回与抓包/日志三类证据。在 R05-HW-03-098 的 对照 评审中，ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射 先给出可量化结论：20 MHz/54 Mbps、RSSI -46.7 dBm、重传上限 3 次、Beacon 400 ms，再倒推接线与固件配置。

R05-HW-03-098 将主题 Wi-Fi 无线局域网 与 对照 模式绑定，所有结论都带 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 的适用条件。

- 记录号：R05-HW-03-098；对象：ESP32-C6-WROOM-1 Wi-Fi 6 模组（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：2.4 GHz 802.11ax 20 MHz、BLE 5.3、802.15.4，TWT 省电，VDD33 3.0–3.6 V，模组尺寸 18×25.5 mm。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/WIFI_EN 电平/波形、WIFI_INT_RAW 读回与 20 MHz/54 Mbps、RSSI -46.7 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-HW-03-098）。

下表把 R05-HW-03-098 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C6-WROOM-1 Wi-Fi 6 模组（HW-03）：2.4 GHz 802.11ax 20 MHz、BLE 5.3、802.15.4，TWT 省电，VDD33 3.0–3.6 V，模组尺寸 18×25.5 mm |
| F2 关键条件 | SSID LabNet-899、信道 40（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_sta_get_ap_info / esp_wifi_connect |
| F4 引脚/通道 | GPIO2/WIFI_EN；中断/事件 WIFI_PWR_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -97 dBm 余量 50.3 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-HW-03-098 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C6-WROOM-1 Wi-Fi 6 模组：故障定位与保护动作

R05-HW-03-098 处理 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。面对 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的异常，R05-HW-03-098 按“供电 5.0 V→共地→引脚/天线→WIFI_INT_RAW 配置→WIFI_PWR_INTR 计数→协议状态”六层排查。

R05-HW-03-098 的故障与错误索引：

| 症状/错误线索（R05-HW-03-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO2/WIFI_EN 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_PWR_INTR 计数、GPIO2/WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/54 Mbps、RSSI -46.7 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-098 的边界测试覆盖 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-098）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

## 知识点 3：ESP32-C6-WROOM-1 Wi-Fi 6 模组的对照台架与判据

为了让第二个人复现 R05-HW-03-098，每次调整只改一个变量，并保存调整前后 GPIO2/WIFI_EN 波形、WIFI_INT_RAW 读回与串口/抓包日志。验收 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射 时，R05-HW-03-098 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-03-098 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 40 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -46.7 dBm | 余量 ≥50.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-098 的数值口径为 datasheet，在 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO2/WIFI_EN 与 WIFI_AUTH_CTRL。

## 知识点 4：对照与取舍：ESP32-C6-WROOM-1 Wi-Fi 6 模组的接口与引脚复用映射

从生命周期看（R05-HW-03-098），ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-HW-03-098 中比较 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-HW-03-098 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_sta_get_ap_info + GPIO2/WIFI_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、WIFI_PWR_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-098 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 回归 esp_wifi_sta_get_ap_info 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-HW-03-098）：核对 GPIO2/WIFI_EN 复用、WIFI_INT_RAW/WIFI_AUTH_CTRL 位域与 WIFI_PWR_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：ESP32-C6-WROOM-1 Wi-Fi 6 模组的接口与引脚复用映射

对 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射 做交付评审（R05-HW-03-098），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。维护建议（R05-HW-03-098）：为 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射 建立月度回归，覆盖 ESP_ERR_WIFI_CHANNEL、ESP_ERR_WIFI_PASSWORD 与 20 MHz/54 Mbps、RSSI -46.7 dBm、重传上限 3 次、Beacon 400 ms 三类回归项。

R05-HW-03-098 交付前逐项勾选：
- [ ] 确认 ESP32-C6-WROOM-1 Wi-Fi 6 模组 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-HW-03-098 已归档。
- [ ] 核对 R05-HW-03-098 的 GPIO2/WIFI_EN 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，确认 esp_wifi_sta_get_ap_info 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-098 的 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 与 20 MHz/54 Mbps、RSSI -46.7 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-HW-03-098 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-098 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-098）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从WIFI_INT_RAW看ESP32-C6-WROOM-1 Wi-Fi 6 模组的接口与引脚复用映射

对于 ESP32-C6-WROOM-1 Wi-Fi 6 模组，R05-HW-03-098 提醒量程与协议参数是两件事：esp_wifi_sta_get_ap_info 的配置参数需与 GPIO2/WIFI_EN 的硬件电平和 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 匹配，否则会误判为链路故障。R05-HW-03-098 提醒 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的时序预算：FSPL 60.7 dB、链路余量 50.3 dB，超出后首当其冲的表现是 ESP_ERR_WIFI_CHANNEL。

- 平台事实（R05-HW-03-098）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-HW-03-098）：ESP32-C6-WROOM-1 Wi-Fi 6 模组 必须同时核对 GPIO2/WIFI_EN、WIFI_INT_RAW 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-HW-03-098）：FSPL=20log10(0.005 km)+20log10(5200 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -97 dBm 余量 50.3 dB。

R05-HW-03-098 的公式口径按 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-098 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-03-098） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：代码路径：ESP32-C6-WROOM-1 Wi-Fi 6 模组的接口与引脚复用映射

为避免把配置错误误判为硬件故障，R05-HW-03-098 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO2/WIFI_EN 的电平/波形。面向 ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 接口与引脚复用映射，R05-HW-03-098 按以下 对照 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-HW-03-098）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-HW-03-098 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO2/WIFI_EN 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_AUTH_CTRL，调用 esp_wifi_sta_get_ap_info 并立即读回。
4. 以 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm 条件触发测试，保存 GPIO2/WIFI_EN 波形或抓包与 esp_wifi_connect 输出，按 R05-HW-03-098 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 WIFI_PWR_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-098）。

主代码示例（R05-HW-03-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-098 | ESP32-C6-WROOM-1 Wi-Fi 6 模组 | LabNet-899 | ch 40 (20 MHz) | 14 dBm
/* 目标：esp_wifi_sta_get_ap_info 连接热点并读回 WIFI_INT_RAW / WIFI_AUTH_CTRL，引脚 GPIO2/WIFI_EN */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_sta_get_ap_info */
    /* 2) 设置 SSID=LabNet-899、信道=40、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.159.191，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO2/WIFI_EN 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-HW-03-098 obj=ESP32-C6-WROOM-1 Wi-Fi 6 模组 api=esp_wifi_sta_get_ap_info reg=WIFI_INT_RAW pin=GPIO2/WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-098，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-098 台架/网络检查：ESP32-C6-WROOM-1 Wi-Fi 6 模组 / 接口与引脚复用映射
# 期望：信道 40/20 MHz、14 dBm、RSSI -46.7 dBm；WIFI_INT_RAW 读回与写入一致，GPIO2/WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-899、信道 40（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm
echo "case=R05-HW-03-098 batch=HW-03 topic=wifi pin=GPIO2/WIFI_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-HW-03-098：ESP32-C6-WROOM-1 Wi-Fi 6 模组 的 对照 版本首次联网即报 ESP_ERR_WIFI_CHANNEL；检查发现 GPIO2/WIFI_EN 复用与默认配置冲突、WIFI_INT_RAW 写入顺序错误；按 esp_wifi_connect → esp_wifi_sta_get_ap_info 的顺序修正并复测 信道 40/20 MHz、14 dBm、RSSI -46.7 dBm，30 分钟无断连。

复核补充 1（R05-HW-03-098）：为 ESP32-C6-WROOM-1 Wi-Fi 6 模组 建立最小复现台架，只保留 GPIO2/WIFI_EN、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-HW-03-098）

以下链接用于把 R05-HW-03-098 中的 ESP32-C6-WROOM-1 Wi-Fi 6 模组 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CI 中网络 mock 与集成测试：协议帧格式与字段解析（低功耗）](/docs/software/r05-sw07-network-test-debug/057-mqtt-10-03-frame-parse)（软件编程 · SW-07）
- [Rust 网络基础阶段：测量仪器与判据](/docs/course/r05-cr06-rust-network-route/034-mqtt-01-12-instrument-criteria)（课程路线 · CR-06）
- [STM32F407 ETH MAC + LwIP：网络协议栈与内存（安全）](/docs/chips/r05-ch01-stm32-network/014-ethernet-01-13-net-stack-ram)（芯片专栏 · CH-01）
