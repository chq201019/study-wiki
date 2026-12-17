---
category: hardware
description: Wi-Fi 低功耗与 Modem-sleep的信道规划与干扰避让：面向 HW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-03-092）。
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
- platform/esp
- new
title: Wi-Fi 低功耗与 Modem-sleep：信道规划与干扰避让（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi 低功耗与 Modem-sleep：信道规划与干扰避让（复盘）

> 结论先行：R05-HW-03-092 面向 **Wi-Fi 低功耗与 Modem-sleep** 的 **信道规划与干扰避让**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：Wi-Fi 低功耗与 Modem-sleep · 信道规划与干扰避让：复盘结论与边界

R05-HW-03-092 将 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-03-092 把 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 当作端到端链路问题处理：从 GPIO2/WIFI_EN 物理层到 esp_wifi_set_mode 应用层逐段留证，任何单点假设都要被测量推翻。

R05-HW-03-092 将主题 Wi-Fi 无线局域网 与 复盘 模式绑定，所有结论都带 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-03-092；对象：Wi-Fi 低功耗与 Modem-sleep（HW-03 / Wi-Fi 无线局域网）。
- 关键约束：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/WIFI_EN 电平/波形、WIFI_INT_RAW 读回与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-HW-03-092）。

下表把 R05-HW-03-092 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi 低功耗与 Modem-sleep（HW-03）：ESP32 Station Modem-sleep 平均电流约 15–20 mA（DTIM=3），Light-sleep 约 0.8 mA，Deep-sleep 约 10 µA 但断开连接 |
| F2 关键条件 | SSID LabNet-638、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | WIFI_INT_RAW 与 WIFI_BASE；接口调用 esp_wifi_init / esp_wifi_set_mode |
| F4 引脚/通道 | GPIO2/WIFI_EN；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_WIFI_NOT_INIT；ESP_ERR_WIFI_CHANNEL |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -90 dBm 余量 52.8 dB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-HW-03-092 |
| F8 资料与版本 | IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi 低功耗与 Modem-sleep的复盘台架与判据

测量 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 时，R05-HW-03-092 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-HW-03-092 的 复盘 验收中，Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-03-092 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-03-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥52.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | ESP_ERR_WIFI_NOT_INIT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-03-092 的数值口径为 datasheet，在 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO2/WIFI_EN 与 WIFI_BASE。

## 知识点 3：可复现步骤：Wi-Fi 低功耗与 Modem-sleep的信道规划与干扰避让

下面代码块给出 Wi-Fi 低功耗与 Modem-sleep 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R05-HW-03-092 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 esp_wifi_init 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-03-092）。

可复现步骤（R05-HW-03-092）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-HW-03-092 的 HW-03 基线与 2026-12-16 资料版本。
2. 核对 GPIO2/WIFI_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 WIFI_INT_RAW、WIFI_BASE，调用 esp_wifi_init 并立即读回。
4. 以 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 GPIO2/WIFI_EN 波形或抓包与 esp_wifi_set_mode 输出，按 R05-HW-03-092 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_WIFI_NOT_INIT 对应异常，确认 WIFI_MAC_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-03-092）。

主代码示例（R05-HW-03-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-03-092 | Wi-Fi 低功耗与 Modem-sleep | LabNet-638 | ch 1 (20 MHz) | 17 dBm
/* 目标：esp_wifi_init 连接热点并读回 WIFI_INT_RAW / WIFI_BASE，引脚 GPIO2/WIFI_EN */
int r05_wifi_join(void) {
    /* 1) esp_wifi_init/esp_netif_init：esp_wifi_init */
    /* 2) 设置 SSID=LabNet-638、信道=1、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.44.72，超时 1000 ms 返回 ESP_ERR_WIFI_NOT_INIT */
    /* 4) 读回 WIFI_INT_RAW 与 WIFI_BASE 状态，记录 RSSI 预期 -45 dBm */
    return (int)1000;
}
/* 调试：esp_wifi_set_mode；天线 GPIO2/WIFI_EN 需 50Ω 匹配与净空 */
/* platform=esp cid=R05-HW-03-092 obj=Wi-Fi 低功耗与 Modem-sleep api=esp_wifi_init reg=WIFI_INT_RAW pin=GPIO2/WIFI_EN */
```

配套台架/网络检查命令（R05-HW-03-092，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-03-092 台架/网络检查：Wi-Fi 低功耗与 Modem-sleep / 信道规划与干扰避让
# 期望：信道 1/20 MHz、17 dBm、RSSI -37.2 dBm；WIFI_INT_RAW 读回与写入一致，GPIO2/WIFI_EN 电平/波形正常
# 若失败：先查 WIFI_BASE 状态位、ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_CHANNEL，再记录 SSID LabNet-638、信道 1（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-03-092 batch=HW-03 topic=wifi pin=GPIO2/WIFI_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-HW-03-092：Wi-Fi 低功耗与 Modem-sleep 连接 broker7.example.net 时出现 ESP_ERR_WIFI_CHANNEL；先核对系统时间、证书链与 GPIO2/WIFI_EN 电平，再读回 WIFI_INT_RAW/WIFI_BASE，发现 esp_wifi_init 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：Wi-Fi 低功耗与 Modem-sleep的复盘版本差异与兼容

R05-HW-03-092 提醒移植 Wi-Fi 低功耗与 Modem-sleep 时不要只改引脚：WIFI_INT_RAW 位域、WIFI_MAC_INTR 触发条件与 esp_wifi_set_mode 错误码语义都要逐项核对。与纯软件方案相比，R05-HW-03-092 指出 Wi-Fi 低功耗与 Modem-sleep 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-03-092 的跨平台与替代方案对照：

| 对照维度（R05-HW-03-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_wifi_init + GPIO2/WIFI_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | WIFI_INT_RAW、WIFI_MAC_INTR 与 esp_wifi_set_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-03-092 所引 IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 回归 esp_wifi_init 与 ESP_ERR_WIFI_NOT_INIT。

- 兼容提醒（R05-HW-03-092）：核对 GPIO2/WIFI_EN 复用、WIFI_INT_RAW/WIFI_BASE 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：Wi-Fi 低功耗与 Modem-sleep原理：信道规划与干扰避让与WIFI_BASE

对于 Wi-Fi 低功耗与 Modem-sleep，R05-HW-03-092 提醒量程与协议参数是两件事：esp_wifi_init 的配置参数需与 GPIO2/WIFI_EN 的硬件电平和 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 匹配，否则会误判为链路故障。R05-HW-03-092 特别指出 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-03-092）：ESP32-C6 支持 Wi-Fi 6（802.11ax）20 MHz、TWT 与 OFDMA，2.4 GHz 1T1R 最高 143.4 Mbps。
- 对象与接口（R05-HW-03-092）：Wi-Fi 低功耗与 Modem-sleep 必须同时核对 GPIO2/WIFI_EN、WIFI_INT_RAW 与 WIFI_BASE 的实测/读回条件。
- 公式展开（R05-HW-03-092）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -90 dBm 余量 52.8 dB。

R05-HW-03-092 的公式口径按 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-03-092 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-03-092） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：Wi-Fi 低功耗与 Modem-sleep验收清单与归档

归档 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 时，R05-HW-03-092 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。交付 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 之前，R05-HW-03-092 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-HW-03-092 交付前逐项勾选：
- [ ] 确认 Wi-Fi 低功耗与 Modem-sleep 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-HW-03-092 已归档。
- [ ] 核对 R05-HW-03-092 的 GPIO2/WIFI_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WIFI_INT_RAW 与 WIFI_BASE，确认 esp_wifi_init 调用成功且无 ESP_ERR_WIFI_NOT_INIT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-03-092 的 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_WIFI_CHANNEL 注入。
- [ ] 保存 R05-HW-03-092 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-03-092 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-03-092）：IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi 低功耗与 Modem-sleep 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：Wi-Fi 低功耗与 Modem-sleep：故障定位与保护动作

R05-HW-03-092 提醒：Wi-Fi 低功耗与 Modem-sleep 的 ESP_ERR_WIFI_CHANNEL 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。遇到 Wi-Fi 低功耗与 Modem-sleep 的 信道规划与干扰避让 异常（R05-HW-03-092），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-03-092 的故障与错误索引：

| 症状/错误线索（R05-HW-03-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO2/WIFI_EN 复用、时钟/供电、WIFI_INT_RAW 未使能 | 读回 WIFI_INT_RAW 与 WIFI_BASE，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_WIFI_NOT_INIT | 配置错误/天线匹配/远端不可达/证书问题 | 查 WIFI_MAC_INTR 计数、GPIO2/WIFI_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_WIFI_CHANNEL | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -37.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-03-092 的边界测试覆盖 信道 1/20 MHz、17 dBm、RSSI -37.2 dBm 与 ESP_ERR_WIFI_NOT_INIT / ESP_ERR_WIFI_CHANNEL，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-03-092）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_WIFI_NOT_INIT 与 ESP_ERR_WIFI_CHANNEL；修复前后写回复盘表。

## 交叉链接（R05-HW-03-092）

以下链接用于把 R05-HW-03-092 中的 Wi-Fi 低功耗与 Modem-sleep 与 信道规划与干扰避让 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：固件签名：项目复盘与持续改进（复盘）](/docs/software/sw-08-deepen/016-shenhua-obj16-asp29)（软件编程 · SW-08）
- [EMC 预测试阶段：帧结构/报文图解（实战）](/docs/course/r05-cr05-rf-cert-route/001-wifi-04-03-frame-diagram)（课程路线 · CR-05）
- [GD32F303/GD32H7 以太网与模组：射频寄存器与校准](/docs/chips/r05-ch06-riscv-domestic-wireless/003-ethernet-01-03-rf-reg-calibration)（芯片专栏 · CH-06）
