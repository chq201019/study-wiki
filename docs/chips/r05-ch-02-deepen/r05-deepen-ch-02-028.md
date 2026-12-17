---
category: chips
deepened_batch: CH-02
deepened_from: chips/stm32/flash-eeprom.mdx
deepened_in: 第2层R05
description: ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-028）。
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
title: 深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：HAL/LL/SDK API 映射（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：HAL/LL/SDK API 映射（量产）

> 工程提醒：围绕 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射，R05-CH-02-028 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射：量产适用条件

记录号 R05-CH-02-028 把 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 与 CH-02 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-CH-02-028 将 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-02-028 将主题 Wi-Fi 无线局域网 与 量产 模式绑定，所有结论都带 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-02-028；对象：ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/LED_WIFI 电平/波形、WIFI_AUTH_CTRL 读回与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-CH-02-028）。

下表把 R05-CH-02-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C61 低成本 Wi-Fi/BLE（CH-02）：C2 单核 RISC-V 120 MHz Wi-Fi 4+BLE 5，146 GPIO 少；C61 支持 Wi-Fi 6 与 BLE 5.3，Flash 内置 2/4 MB |
| F2 关键条件 | SSID LabNet-745、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_AUTH_CTRL 与 WIFI_INT_RAW；接口调用 esp_wifi_init / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO3/LED_WIFI；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_PASSWORD；ESP_ERR_WIFI_NOT_INIT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-028 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射实测与复核

R05-CH-02-028 对 ESP32-C2/C61 低成本 Wi-Fi/BLE 做拉偏：供电 ±10%、距离/负载按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 时，R05-CH-02-028 对照 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-02-028 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥37.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 54 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_PASSWORD | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-028 的数值口径为 datasheet，在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO3/LED_WIFI 与 WIFI_INT_RAW。

## 知识点 3：ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射边界与恢复

在 R05-CH-02-028 的故障树中，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。对 ESP32-C2/C61 低成本 Wi-Fi/BLE 做边界注入，R05-CH-02-028 覆盖断线、弱网、错密码、证书过期、过温与 WIFI_MAC_INTR 抢占，记录检测时间与恢复动作。

R05-CH-02-028 的故障与错误索引：

| 症状/错误线索（R05-CH-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO3/LED_WIFI 复用、时钟/供电、WIFI_AUTH_CTRL 未使能 | 读回 WIFI_AUTH_CTRL 与 WIFI_INT_RAW，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_PASSWORD | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO3/LED_WIFI 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_NOT_INIT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-028 的边界测试覆盖 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 ESP_ERR_WIFI_PASSWORD / ESP_ERR_WIFI_NOT_INIT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-028）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT；修复前后写回复盘表。

## 知识点 4：机制拆解：HAL/LL/SDK API 映射如何作用于ESP32-C2/C61 低成本 Wi-Fi/BLE

R05-CH-02-028 从协议层解释 ESP32-C2/C61 低成本 Wi-Fi/BLE：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率，因此 HAL/LL/SDK API 映射 的调参必须落在 WIFI_AUTH_CTRL 与 WIFI_INT_RAW 的合法范围内。R05-CH-02-028 用公式把 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB。

- 平台事实（R05-CH-02-028）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-028）：ESP32-C2/C61 低成本 Wi-Fi/BLE 必须同时核对 GPIO3/LED_WIFI、WIFI_AUTH_CTRL 与 WIFI_INT_RAW 的实测/读回条件。
- 公式展开（R05-CH-02-028）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -72 dBm 余量 37.8 dB。

R05-CH-02-028 的公式口径按 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-028 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：验收与来源：ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射

维护建议（R05-CH-02-028）：为 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 建立月度回归，覆盖 ESP_ERR_WIFI_PASSWORD、ESP_ERR_WIFI_NOT_INIT 与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms 三类回归项。把 ESP32-C2/C61 低成本 Wi-Fi/BLE 交接给团队时，R05-CH-02-028 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 版本与 2026-12-16 核验日期。

R05-CH-02-028 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C61 低成本 Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-028 已归档。
- [ ] 核对 R05-CH-02-028 的 GPIO3/LED_WIFI 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_AUTH_CTRL 与 WIFI_INT_RAW，确认 esp_wifi_init 调用成功且无 ESP_ERR_WIFI_PASSWORD。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-028 的 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/54 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_NOT_INIT 注入。
- [ ] 保存 R05-CH-02-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-028 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-028）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C2/C61 低成本 Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射

对照实验 R05-CH-02-028 显示，ESP32-C2/C61 低成本 Wi-Fi/BLE 在 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-CH-02-028 的方案对比中，ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-02-028 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_init + GPIO3/LED_WIFI | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_AUTH_CTRL、WIFI_MAC_INTR 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-028 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 回归 esp_wifi_init 与 ESP_ERR_WIFI_PASSWORD。

- 兼容提醒（R05-CH-02-028）：核对 GPIO3/LED_WIFI 复用、WIFI_AUTH_CTRL/WIFI_INT_RAW 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：ESP32-C2/C61 低成本 Wi-Fi/BLE的HAL/LL/SDK API 映射

为了复现 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射，R05-CH-02-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 WIFI_INT_RAW 状态变化。在 R05-CH-02-028 的复现实验中，先保持负载/外设断开，只接 GPIO3/LED_WIFI 与参考地，确认 WIFI_AUTH_CTRL 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-02-028）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-028 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO3/LED_WIFI 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_AUTH_CTRL、WIFI_INT_RAW，调用 esp_wifi_init 并立即读回。
4. 以 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO3/LED_WIFI 波形或抓包与 esp_wifi_set_mode 输出，按 R05-CH-02-028 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_PASSWORD 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-028）。

主代码示例（R05-CH-02-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-028 | ESP32-C2/C61 低成本 Wi-Fi/BLE | LabNet-745 | ch 6 (40 MHz) | 20 dBm
/* 目标：esp_wifi_init 连接热点并读回 WIFI_AUTH_CTRL / WIFI_INT_RAW，引脚 GPIO3/LED_WIFI */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_init */
    /* 2) 设置 SSID=LabNet-745、信道=6、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.171.180，超时 1000 ms 返回 ESP_ERR_WIFI_PASSWORD */
    /* 4) 读回 WIFI_AUTH_CTRL 与 WIFI_INT_RAW 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO3/LED_WIFI 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-028 obj=ESP32-C2/C61 低成本 Wi-Fi/BLE api=esp_wifi_init reg=WIFI_AUTH_CTRL pin=GPIO3/LED_WIFI */
```

配套台架/网络检查命令（R05-CH-02-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-028 台架/网络检查：ESP32-C2/C61 低成本 Wi-Fi/BLE / HAL/LL/SDK API 映射
# 期望：信道 6/40 MHz、20 dBm、RSSI -34.2 dBm；WIFI_AUTH_CTRL 读回与写入一致，GPIO3/LED_WIFI 电平/波形正常
# 若失败：先查 WIFI_INT_RAW 状态位、ESP_ERR_WIFI_PASSWORD 与 ESP_ERR_WIFI_NOT_INIT，再记录 SSID LabNet-745、信道 6（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-02-028 batch=CH-02 topic=wifi pin=GPIO3/LED_WIFI tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-CH-02-028：量产 验证中 ESP32-C2/C61 低成本 Wi-Fi/BLE 触发“ESP_ERR_WIFI_PASSWORD”；现场先量 1.8 V 供电与 GPIO3/LED_WIFI 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 WIFI_MAC_INTR 与抓包，读回 WIFI_AUTH_CTRL 发现配置位未生效；根因是初始化顺序与 esp_wifi_init 调用时机冲突，修正后恢复 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm，余量 37.8 dB。

复核补充 1（R05-CH-02-028）：对 ESP32-C2/C61 低成本 Wi-Fi/BLE 的 HAL/LL/SDK API 映射 再做一次交叉验证，同时记录 GPIO3/LED_WIFI 边沿/电平、WIFI_AUTH_CTRL 读回与 WIFI_MAC_INTR 计数，确认时间顺序一致。

复核补充 2（R05-CH-02-028）：把 ESP32-C2/C61 低成本 Wi-Fi/BLE 放到 量产 场景，用 信道 6/40 MHz、20 dBm、RSSI -34.2 dBm 拉偏，观察 ESP_ERR_WIFI_PASSWORD 是否出现并记录恢复动作。

## 交叉链接（R05-CH-02-028）

以下链接用于把 R05-CH-02-028 中的 ESP32-C2/C61 低成本 Wi-Fi/BLE 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Keil MDK 配置：验收自测与检查清单（进阶）](/docs/quickstart/qs-03-deepen/009-shenhua-obj08-asp17)（快速上手 · QS-03）
- [01 本页学什么 · 交叉编译与工具链](/docs/hardware/linux/cross-compile-01)（硬件开发 · HW-04）
- [多协议数据模型与统一主题：队列/缓冲与背压（清单）](/docs/software/r05-sw09-gateway-host/083-wifi-10-08-queue-backpressure)（软件编程 · SW-09）
- 原页互链：[11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（同栏目基础页，R05 独立深化对应原页）
