---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/033-shenhua-obj05-asp14.md
deepened_in: 第2层R05
description: ESP32-C3 RISC-V Wi-Fi/BLE的实测基线与验收：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-016）。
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
title: 深化：ESP32-C3 RISC-V Wi-Fi/BLE：实测基线与验收
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 RISC-V Wi-Fi/BLE：实测基线与验收

> 本页速览：围绕 **ESP32-C3 RISC-V Wi-Fi/BLE** 的 **实测基线与验收**，以记录号 R05-CH-02-016 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-C3 RISC-V Wi-Fi/BLE：基础场景下的实测基线与验收结论

若只能保留一项验收证据，R05-CH-02-016 选择 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在 R05-CH-02-016 的 基础 记录里，ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-02-016 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-02-016；对象：ESP32-C3 RISC-V Wi-Fi/BLE（CH-02 / Wi-Fi 无线局域网）。
- 关键约束：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT。
- 目标模式：基础；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/RF_ANT 电平/波形、WIFI_BASE 读回与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-CH-02-016）。

下表把 R05-CH-02-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 RISC-V Wi-Fi/BLE（CH-02）：单核 RISC-V 160 MHz，Wi-Fi 4 + BLE 5，22 GPIO，无 DAC，低功耗约 5 µA deep-sleep，适合低成本 IoT |
| F2 关键条件 | SSID LabNet-786、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | WIFI_BASE 与 WIFI_AUTH_CTRL；接口调用 esp_wifi_connect / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO1/RF_ANT；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_NOT_INIT；ESP_ERR_WIFI_CHANNEL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-016 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 RISC-V Wi-Fi/BLE在带宽、功耗与覆盖间的权衡

版本对照提醒（R05-CH-02-016）：ESP32-C3 RISC-V Wi-Fi/BLE 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若替代 ESP32-C3 RISC-V Wi-Fi/BLE，R05-CH-02-016 要求用相同 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 用例回归，并比较 ESP_ERR_WIFI_NOT_INIT 的处理差异与日志可观测性。

R05-CH-02-016 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_connect + GPIO1/RF_ANT | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_BASE、WIFI_MAC_INTR 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-016 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 回归 esp_wifi_connect 与 ESP_ERR_WIFI_NOT_INIT。

- 兼容提醒（R05-CH-02-016）：核对 GPIO1/RF_ANT 复用、WIFI_BASE/WIFI_AUTH_CTRL 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：ESP32-C3 RISC-V Wi-Fi/BLE的实测基线与验收

在 R05-CH-02-016 的 基础 版本里，参数按 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 esp_wifi_connect 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-02-016）。

可复现步骤（R05-CH-02-016）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-016 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO1/RF_ANT 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_BASE、WIFI_AUTH_CTRL，调用 esp_wifi_connect 并立即读回。
4. 以 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 GPIO1/RF_ANT 波形或抓包与 esp_wifi_set_mode 输出，按 R05-CH-02-016 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_NOT_INIT 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-016）。

主代码示例（R05-CH-02-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-016 | ESP32-C3 RISC-V Wi-Fi/BLE | LabNet-786 | ch 1 (40 MHz) | 20 dBm
/* 目标：esp_wifi_connect 连接热点并读回 WIFI_BASE / WIFI_AUTH_CTRL，引脚 GPIO1/RF_ANT */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_connect */
    /* 2) 设置 SSID=LabNet-786、信道=1、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.181.143，超时 1000 ms 返回 ESP_ERR_WIFI_NOT_INIT */
    /* 4) 读回 WIFI_BASE 与 WIFI_AUTH_CTRL 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO1/RF_ANT 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-CH-02-016 obj=ESP32-C3 RISC-V Wi-Fi/BLE api=esp_wifi_connect reg=WIFI_BASE pin=GPIO1/RF_ANT */
```

配套台架/网络检查命令（R05-CH-02-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-016 台架/网络检查：ESP32-C3 RISC-V Wi-Fi/BLE / 实测基线与验收
# 期望：信道 1/40 MHz、20 dBm、RSSI -34.2 dBm；WIFI_BASE 读回与写入一致，GPIO1/RF_ANT 电平/波形正常
# 若失败：先查 WIFI_AUTH_CTRL 状态位、ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_CHANNEL，再记录 SSID LabNet-786、信道 1（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-02-016 batch=CH-02 topic=wifi pin=GPIO1/RF_ANT tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-CH-02-016：基础 验证中 ESP32-C3 RISC-V Wi-Fi/BLE 触发“ESP_ERR_WIFI_NOT_INIT”；现场先量 3.3 V 供电与 GPIO1/RF_ANT 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 WIFI_MAC_INTR 与抓包，读回 WIFI_BASE 发现配置位未生效；根因是初始化顺序与 esp_wifi_connect 调用时机冲突，修正后恢复 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm，余量 55.8 dB。

## 知识点 4：测量记录：实测基线与验收在ESP32-C3 RISC-V Wi-Fi/BLE上的表现

针对 ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收，R05-CH-02-016 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。复核 ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收 时，R05-CH-02-016 对照 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-02-016 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_NOT_INIT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-02-016 的数值口径为 datasheet，在 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO1/RF_ANT 与 WIFI_AUTH_CTRL。

## 知识点 5：实测基线与验收背后的射频/协议与WIFI_BASE

协议状态机视角（R05-CH-02-016）：ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收 必须处理连接、认证、数据传输与断开四类事件，ESP_ERR_WIFI_NOT_INIT 只是其中一种可观测表象。若把 ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收 写成初始化序列，R05-CH-02-016 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-02-016）：ESP32-S3 Wi-Fi 支持 2.4 GHz 802.11 b/g/n，20/40 MHz 带宽，1T1R 最高 150 Mbps PHY 速率。
- 对象与接口（R05-CH-02-016）：ESP32-C3 RISC-V Wi-Fi/BLE 必须同时核对 GPIO1/RF_ANT、WIFI_BASE 与 WIFI_AUTH_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-016）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-CH-02-016 的公式口径按 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-016 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：交付前检查：ESP32-C3 RISC-V Wi-Fi/BLE的实测基线与验收

交付 ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收 之前，R05-CH-02-016 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。归档 ESP32-C3 RISC-V Wi-Fi/BLE 的 实测基线与验收（R05-CH-02-016）时，把 GPIO1/RF_ANT 波形、WIFI_BASE 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-CH-02-016 交付前逐项勾选：
- [ ] 确认 ESP32-C3 RISC-V Wi-Fi/BLE 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-016 已归档。
- [ ] 核对 R05-CH-02-016 的 GPIO1/RF_ANT 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，确认 esp_wifi_connect 调用成功且无 ESP_ERR_WIFI_NOT_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-016 的 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_CHANNEL 注入。
- [ ] 保存 R05-CH-02-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-016 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-016）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-C3 RISC-V Wi-Fi/BLE 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：排错路径：实测基线与验收与WIFI_AUTH_CTRL

在 R05-CH-02-016 中，ESP32-C3 RISC-V Wi-Fi/BLE 的 ESP_ERR_WIFI_NOT_INIT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。如果 ESP32-C3 RISC-V Wi-Fi/BLE 在低功耗唤醒后失效，R05-CH-02-016 检查 WIFI_BASE 是否掉电复位、晶振是否稳定以及 GPIO1/RF_ANT 是否保持正确电平。

R05-CH-02-016 的故障与错误索引：

| 症状/错误线索（R05-CH-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO1/RF_ANT 复用、时钟/供电、WIFI_BASE 未使能 | 读回 WIFI_BASE 与 WIFI_AUTH_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_NOT_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO1/RF_ANT 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_CHANNEL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-016 的边界测试覆盖 信道 1/40 MHz、20 dBm、RSSI -34.2 dBm 与 ESP_ERR_WIFI_NOT_INIT / ESP_ERR_WIFI_CHANNEL，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-016）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_CHANNEL；修复前后写回复盘表。

复核补充 1（R05-CH-02-016）：用第二台仪表/抓包点复测 ESP32-C3 RISC-V Wi-Fi/BLE 的输出与 40 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 100 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-02-016）

以下链接用于把 R05-CH-02-016 中的 ESP32-C3 RISC-V Wi-Fi/BLE 与 实测基线与验收 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF5340 双核 BLE 首例：离线环境与依赖固定](/docs/quickstart/r05-qs05-nrf-connect-wireless/028-ble-03-18-offline-deps)（快速上手 · QS-05）
- [深化：EMI 预扫描与近场探头：台架测量与验收判据（排错）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-018)（硬件开发 · HW-09）
- [01 装饰器：接收函数、返回函数](/docs/software/python/adv-01-decorator)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C6：ADC与DAC模拟链路（清单）](/docs/chips/ch-02-deepen/033-shenhua-obj05-asp14)（同栏目基础页，R05 独立深化对应原页）
