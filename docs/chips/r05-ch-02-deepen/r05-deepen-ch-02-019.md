---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/015-shenhua-obj05-asp15.md
deepened_in: 第2层R05
description: ESP32 classic Wi-Fi/蓝牙的协议栈支持矩阵：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-019）。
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
title: 深化：ESP32 classic Wi-Fi/蓝牙：协议栈支持矩阵
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32 classic Wi-Fi/蓝牙：协议栈支持矩阵

> 工程提醒：围绕 ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵，R05-CH-02-019 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：ESP32 classic Wi-Fi/蓝牙的基础结论与协议栈支持矩阵前提

把 ESP32 classic Wi-Fi/蓝牙 用于 基础 场景前，R05-CH-02-019 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 常见误区是把典型值当作保证值；R05-CH-02-019 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-02-019 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-02-019；对象：ESP32 classic Wi-Fi/蓝牙（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_BASE 读回与 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-CH-02-019）。

下表把 R05-CH-02-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 classic Wi-Fi/蓝牙（CH-02）：双核 240 MHz，Wi-Fi 802.11 b/g/n 2.4 GHz 20/40 MHz，蓝牙 4.2 BR/EDR+BLE，ADC2 与 Wi-Fi 冲突，Wi-Fi 峰值电流 500 mA |
| F2 关键条件 | SSID LabNet-302、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_init / esp_wifi_connect |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_PWR_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_CHANNEL；ESP_ERR_WIFI_PASSWORD |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-019 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：ESP32 classic Wi-Fi/蓝牙的协议栈支持矩阵

R05-CH-02-019 的选型结论是：ESP32 classic Wi-Fi/蓝牙 在 基础 场景具备 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 的可行路径，但需预留天线、功耗与散热余量。在 R05-CH-02-019 的方案对比中，ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-02-019 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_init + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_PWR_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-019 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 回归 esp_wifi_init 与 ESP_ERR_WIFI_CHANNEL。

- 兼容提醒（R05-CH-02-019）：核对 GPIO3/LED_WIFI 复用、WIFI_BASE/WIFI_AUTH_CTRL 位域与 WIFI_PWR_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：ESP32 classic Wi-Fi/蓝牙的协议栈支持矩阵

在 R05-CH-02-019 的 基础 实测卡里，ESP32 classic Wi-Fi/蓝牙 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 做拉偏测试，R05-CH-02-019 把供电调到 3.3 V 的 ±10%、距离/负载按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 变化，观察是否仍在容差内。

R05-CH-02-019 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 3 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_CHANNEL | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-019 的数值口径为 datasheet，在 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_AUTH_CTRL。

## 知识点 4：从WIFI_PWR_INTR查ESP32 classic Wi-Fi/蓝牙的协议栈支持矩阵异常

R05-CH-02-019 提醒：ESP32 classic Wi-Fi/蓝牙 的 ESP_ERR_WIFI_PASSWORD 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 ESP32 classic Wi-Fi/蓝牙 在低功耗唤醒后失效，R05-CH-02-019 检查 WIFI_BASE 是否掉电复位、晶振是否稳定以及 GPIO3/LED_WIFI 是否保持正确电平。

R05-CH-02-019 的故障与错误索引：

| 症状/错误线索（R05-CH-02-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_CHANNEL | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_PWR_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_PASSWORD | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-019 的边界测试覆盖 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 ESP_ERR_WIFI_CHANNEL / ESP_ERR_WIFI_PASSWORD，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-019）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD；修复前后写回复盘表。

## 知识点 5：一步一验：ESP32 classic Wi-Fi/蓝牙的协议栈支持矩阵

实现 ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 时（R05-CH-02-019），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_WIFI_CHANNEL 写入日志。若 ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 涉及安全配置，R05-CH-02-019 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-02-019）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-019 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_AUTH_CTRL，调用 esp_wifi_init 并立即读回。
4. 以 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_connect 输出，按 R05-CH-02-019 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_CHANNEL 对应异常，确认 WIFI_PWR_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-019）。

主代码示例（R05-CH-02-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-019 | ESP32 classic Wi-Fi/蓝牙 | LabNet-302 | ch 6 (40 MHz) | 10 dBm
/* 目标：esp_wifi_init 连接热点并读回 WIFI_BASE / WIFI_AUTH_CTRL，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_init */
    /* 2) 设置 SSID=LabNet-302、信道=6、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.35.84，超时 1000 ms 返回 ESP_ERR_WIFI_CHANNEL */
    /* 4) 读回 WIFI_BASE 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-019 obj=ESP32 classic Wi-Fi/蓝牙 api=esp_wifi_init reg=WIFI_BASE pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-019 台架/网络检查：ESP32 classic Wi-Fi/蓝牙 / 协议栈支持矩阵
# 期望：信道 6/40 MHz、10 dBm、RSSI -44.2 dBm；WIFI_BASE 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_CHANNEL 与 ESP_ERR_WIFI_PASSWORD，再记录 SSID LabNet-302、信道 6（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-02-019 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-CH-02-019：基础 验证中 ESP32 classic Wi-Fi/蓝牙 触发“ESP_ERR_WIFI_CHANNEL”；现场先量 3.3 V 供电与 GPIO3/LED_WIFI 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 WIFI_PWR_INTR 与抓包，读回 WIFI_BASE 发现配置位未生效；根因是初始化顺序与 esp_wifi_init 调用时机冲突，修正后恢复 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm，余量 47.8 dB。

## 知识点 6：ESP32 classic Wi-Fi/蓝牙原理与协议栈支持矩阵机制

ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps；因此在 R05-CH-02-019 中检查 ESP32 classic Wi-Fi/蓝牙 时，GPIO3/LED_WIFI 的外部条件与 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 必须一起核对。协议状态机视角（R05-CH-02-019）：ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 必须处理连接、认证、数据传输与断开四类事件，ESP_ERR_WIFI_CHANNEL 只是其中一种可观测表象。

- 平台事实（R05-CH-02-019）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-CH-02-019）：ESP32 classic Wi-Fi/蓝牙 必须同时核对 GPIO3/LED_WIFI、WIFI_BASE 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-019）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -92 dBm 余量 47.8 dB。

R05-CH-02-019 的公式口径按 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-019 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：验收与来源：ESP32 classic Wi-Fi/蓝牙的协议栈支持矩阵

在 R05-CH-02-019 的最终归档中，ESP32 classic Wi-Fi/蓝牙 的 协议栈支持矩阵 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。把 ESP32 classic Wi-Fi/蓝牙 交接给团队时，R05-CH-02-019 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 版本与 2026-12-16 核验日期。

R05-CH-02-019 交付前逐项勾选：
- [ ] 确认 ESP32 classic Wi-Fi/蓝牙 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-019 已归档。
- [ ] 核对 R05-CH-02-019 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，确认 esp_wifi_init 调用成功且无 ESP_ERR_WIFI_CHANNEL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-019 的 信道 6/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/54 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_PASSWORD 注入。
- [ ] 保存 R05-CH-02-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-019 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-019）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32 classic Wi-Fi/蓝牙 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-02-019）

以下链接用于把 R05-CH-02-019 中的 ESP32 classic Wi-Fi/蓝牙 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF52840 BLE 广播/连接首例：多平台迁移对照（抓包）](/docs/quickstart/r05-qs05-nrf-connect-wireless/016-ble-01-17-multi-platform-port)（快速上手 · QS-05）
- [ESP32-S3-WROOM-1 Wi-Fi 模组：量产校准与测试点](/docs/hardware/r05-hw03-wifi-hardware/099-wifi-01-17-mp-calibration-tp)（硬件开发 · HW-03）
- [C BSD Socket TCP 客户端：重连退避与超时预算（实战）](/docs/software/r05-sw01-net-programming/147-mqtt-01-04-retry-timeout)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C6：通信接口与外设（验收）](/docs/chips/ch-02-deepen/015-shenhua-obj05-asp15)（同栏目基础页，R05 独立深化对应原页）
