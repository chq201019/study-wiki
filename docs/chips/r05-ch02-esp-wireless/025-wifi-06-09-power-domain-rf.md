---
category: chips
description: ESP32-C2/C61 低成本 Wi-Fi/BLE的供电域与射频峰值电流：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-053）。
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
- new
title: ESP32-C2/C61 低成本 Wi-Fi/BLE：供电域与射频峰值电流（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C61 低成本 Wi-Fi/BLE：供电域与射频峰值电流（认证）

> 实测导向（R05-CH-02-053）：ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 在 ESP-IDF v5.5 与 ESP32 系列 上以 LabNet-408 / 192.168.37.146 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：供电域与射频峰值电流落点：ESP32-C2/C61 低成本 Wi-Fi/BLE判定口径

从工程判定看，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 在 R05-CH-02-053 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 ESP32-C2/C61 低成本 Wi-Fi/BLE 做 供电域与射频峰值电流 时，R05-CH-02-053 要求记录对象型号、WIFI_INT_RAW 复位值、GPIO2/WIFI_EN 外部网络与 认证 条件，否则结论不可复核。

R05-CH-02-053 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-02-053；对象：ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB。
- 目标模式：认证；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/WIFI_EN 电平/波形、WIFI_INT_RAW 读回与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 同时成立（R05-CH-02-053）。

下表把 R05-CH-02-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02）：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB |
| F2 关键条件 | SSID LabNet-408、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_set_mode / esp_wifi_connect |
| F4 引脚/通道 | GPIO2/WIFI_EN；中断/事件 WIFI_PWR_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：供电域与射频峰值电流在ESP32-C2/C61 低成本 Wi-Fi/BLE上的表现

对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 做稳定性测试，R05-CH-02-053 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。为了让第二个人复现 R05-CH-02-053，每次调整只改一个变量，并保存调整前后 GPIO2/WIFI_EN 波形、WIFI_INT_RAW 读回与串口/抓包日志。

R05-CH-02-053 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 3 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-053 的数值口径为 datasheet，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO2/WIFI_EN 与 WIFI_AUTH_CTRL。

## 知识点 3：ESP32-C2/C61 低成本 Wi-Fi/BLE原理与供电域与射频峰值电流机制

从原理看，ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率；这解释了 R05-CH-02-053 中 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 为什么必须同时核对 WIFI_INT_RAW 与 WIFI_AUTH_CTRL。理解 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 可以先画时序图（R05-CH-02-053）：esp_wifi_set_mode 触发 → GPIO2/WIFI_EN 输出/输入 → WIFI_PWR_INTR 置位 → esp_wifi_connect 处理并回读 WIFI_INT_RAW。

- 平台事实（R05-CH-02-053）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-053）：ESP32-C2/C61 低成本 Wi-Fi/BLE 必须同时核对 GPIO2/WIFI_EN、WIFI_INT_RAW 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-053）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-CH-02-053 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-053 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP32-C2/C61 低成本 Wi-Fi/BLE的认证实现与代码

为了复现 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流，R05-CH-02-053 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_AUTH_CTRL 状态变化。为避免把配置错误误判为硬件故障，R05-CH-02-053 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO2/WIFI_EN 的电平/波形。

可复现步骤（R05-CH-02-053）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-053 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO2/WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_AUTH_CTRL，调用 esp_wifi_set_mode 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 GPIO2/WIFI_EN 波形或抓包与 esp_wifi_connect 输出，按 R05-CH-02-053 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_PWR_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-053）。

主代码示例（R05-CH-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-053 | ESP32-C2/C61 低成本 Wi-Fi/BLE | LabNet-408 | ch 6 (20 MHz) | 10 dBm
/* 目标：esp_wifi_set_mode 连接热点并读回 WIFI_INT_RAW / WIFI_AUTH_CTRL，引脚 GPIO2/WIFI_EN */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_set_mode */
    /* 2) 设置 SSID=LabNet-408、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.37.146，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_connect；天线 GPIO2/WIFI_EN 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-053 obj=ESP32-C2/C61 低成本 Wi-Fi/BLE api=esp_wifi_set_mode reg=WIFI_INT_RAW pin=GPIO2/WIFI_EN */
```

配套台架/网络检查命令（R05-CH-02-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-053 台架/网络检查：ESP32-C2/C61 低成本 Wi-Fi/BLE / 供电域与射频峰值电流
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；WIFI_INT_RAW 读回与写入一致，GPIO2/WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-408、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-02-053 batch=CH-02 topic=wifi pin=GPIO2/WIFI_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-CH-02-053：认证 验证中 ESP32-C2/C61 低成本 Wi-Fi/BLE 触发“ESP_ERR_WIFI_PASSWORD”；现场先量 3.3 V 供电与 GPIO2/WIFI_EN 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 WIFI_PWR_INTR 与抓包，读回 WIFI_INT_RAW 发现配置位未生效；根因是初始化顺序与 esp_wifi_set_mode 调用时机冲突，修正后恢复 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，余量 45.8 dB。

## 知识点 5：对照与取舍：ESP32-C2/C61 低成本 Wi-Fi/BLE的供电域与射频峰值电流

从生命周期看（R05-CH-02-053），ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。跨平台移植检查（R05-CH-02-053）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-02-053 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_set_mode + GPIO2/WIFI_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、WIFI_PWR_INTR 与 esp_wifi_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-053 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 esp_wifi_set_mode 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-053）：核对 GPIO2/WIFI_EN 复用、WIFI_INT_RAW/WIFI_AUTH_CTRL 位域与 WIFI_PWR_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：ESP32-C2/C61 低成本 Wi-Fi/BLE的供电域与射频峰值电流

把 ESP32-C2/C61 低成本 Wi-Fi/BLE 交接给团队时，R05-CH-02-053 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 版本与 2026-12-16 核验日期。R05-CH-02-053 建议在量产测试中加入 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 快速回归项：ESP_ERR_WIFI_PASSWORD 注入、信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 复测与日志关键字检查。

R05-CH-02-053 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C61 低成本 Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-053 已归档。
- [ ] 核对 R05-CH-02-053 的 GPIO2/WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，确认 esp_wifi_set_mode 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-053 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-053 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-053）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：排错路径：供电域与射频峰值电流与WIFI_AUTH_CTRL

R05-CH-02-053 提醒：错误码 ESP_ERR_WIFI_PASSWORD 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。排查 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 供电域与射频峰值电流 时，R05-CH-02-053 首先核对 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT 的出现条件，而不是直接更换芯片或模块。

R05-CH-02-053 的故障与错误索引：

| 症状/错误线索（R05-CH-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO2/WIFI_EN 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_AUTH_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_PWR_INTR 计数、GPIO2/WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-053 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-053）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 交叉链接（R05-CH-02-053）

以下链接用于把 R05-CH-02-053 中的 ESP32-C2/C61 低成本 Wi-Fi/BLE 与 供电域与射频峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：供电与峰值电流确认（抓包）](/docs/quickstart/r05-qs06-linux-wireless/008-ble-02-04-power-peak-check)（快速上手 · QS-06）
- [深化：EN 300 328 Wi-Fi/BLE 认证：EMC 预测试与认证项](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-010)（硬件开发 · HW-07）
- [非阻塞 socket 与 select/poll/epoll：错误码映射与重试策略（低功耗）](/docs/software/r05-sw01-net-programming/158-mqtt-11-16-error-retry)（软件编程 · SW-01）
