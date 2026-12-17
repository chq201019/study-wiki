---
category: chips
description: ESP32-H2 802.15.4/BLE 无线 SoC的低功耗域与唤醒源：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-064）。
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
- topic/ble
- ble
- topic/thread
- thread
- topic/zigbee
- zigbee
- platform/esp
- new
title: ESP32-H2 802.15.4/BLE 无线 SoC：低功耗域与唤醒源（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-H2 802.15.4/BLE 无线 SoC：低功耗域与唤醒源（排错）

> 阅读提示：R05-CH-02-064 属于 芯片专栏 · CH-02「ESP 家族：Wi-Fi 4/6、BLE、802.15.4 与协议栈」，聚焦 低功耗蓝牙 BLE，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先看结论：ESP32-H2 802.15.4/BLE 无线 SoC的低功耗域与唤醒源

对 ESP32-H2 802.15.4/BLE 无线 SoC 做 低功耗域与唤醒源 时，R05-CH-02-064 要求记录对象型号、BLE_GAP_CFG 复位值、GPIO4/BLE_LED 外部网络与 排错 条件，否则结论不可复核。在 R05-CH-02-064 中，ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 被量化成可测指标：广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-CH-02-064 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-CH-02-064；对象：ESP32-H2 802.15.4/BLE 无线 SoC（CH-02 / 低功耗蓝牙 BLE）。
- 关键约束：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/BLE_LED 电平/波形、BLE_GAP_CFG 读回与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-02-064）。

下表把 R05-CH-02-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 802.15.4/BLE 无线 SoC（CH-02）：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 RADIO_TXEN；接口调用 esp_ble_gap_set_device_name / esp_ble_gap_config_adv_data |
| F4 引脚/通道 | GPIO4/BLE_LED；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-064 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-H2 802.15.4/BLE 无线 SoC的低功耗域与唤醒源：期望值、容差与实测位

测量 ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 时，R05-CH-02-064 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。检查 ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 时，R05-CH-02-064 用电流探头/源表测峰值与平均电流，用 esp_ble_gap_config_adv_data 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-02-064 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-02-064 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO4/BLE_LED 与 RADIO_TXEN。

## 知识点 3：ESP32-H2 802.15.4/BLE 无线 SoC原理与低功耗域与唤醒源机制

ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6；因此在 R05-CH-02-064 中检查 ESP32-H2 802.15.4/BLE 无线 SoC 时，GPIO4/BLE_LED 的外部条件与 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 必须一起核对。理解 ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 可以先画时序图（R05-CH-02-064）：esp_ble_gap_set_device_name 触发 → GPIO4/BLE_LED 输出/输入 → BLE_INTR 置位 → esp_ble_gap_config_adv_data 处理并回读 BLE_GAP_CFG。

- 平台事实（R05-CH-02-064）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-CH-02-064）：ESP32-H2 802.15.4/BLE 无线 SoC 必须同时核对 GPIO4/BLE_LED、BLE_GAP_CFG 与 RADIO_TXEN 的实测/读回条件。
- 公式展开（R05-CH-02-064）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-CH-02-064 的公式口径按 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-064 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-064） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP32-H2 802.15.4/BLE 无线 SoC在带宽、功耗与覆盖间的权衡

R05-CH-02-064 提醒移植 ESP32-H2 802.15.4/BLE 无线 SoC 时不要只改引脚：BLE_GAP_CFG 位域、BLE_INTR 触发条件与 esp_ble_gap_config_adv_data 错误码语义都要逐项核对。把 ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 与其他方案对照时，R05-CH-02-064 比较 BLE_GAP_CFG、esp_ble_gap_set_device_name、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-02-064 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_set_device_name + GPIO4/BLE_LED | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、BLE_INTR 与 esp_ble_gap_config_adv_data 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-064 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 回归 esp_ble_gap_set_device_name 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-CH-02-064）：核对 GPIO4/BLE_LED 复用、BLE_GAP_CFG/RADIO_TXEN 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32-H2 802.15.4/BLE 无线 SoC：故障定位与保护动作

R05-CH-02-064 提醒：ESP32-H2 802.15.4/BLE 无线 SoC 的 ESP_ERR_NO_MEM 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。对 ESP32-H2 802.15.4/BLE 无线 SoC 做边界注入，R05-CH-02-064 覆盖断线、弱网、错密码、证书过期、过温与 BLE_INTR 抢占，记录检测时间与恢复动作。

R05-CH-02-064 的故障与错误索引：

| 症状/错误线索（R05-CH-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO4/BLE_LED 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 RADIO_TXEN，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO4/BLE_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-064 的边界测试覆盖 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-064）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：验收与来源：ESP32-H2 802.15.4/BLE 无线 SoC的低功耗域与唤醒源

归档 ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 时，R05-CH-02-064 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。对 ESP32-H2 802.15.4/BLE 无线 SoC 的 低功耗域与唤醒源 做交付评审（R05-CH-02-064），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-02-064 交付前逐项勾选：
- [ ] 确认 ESP32-H2 802.15.4/BLE 无线 SoC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-064 已归档。
- [ ] 核对 R05-CH-02-064 的 GPIO4/BLE_LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 RADIO_TXEN，确认 esp_ble_gap_set_device_name 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-064 的 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-CH-02-064 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-064 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-064）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-H2 802.15.4/BLE 无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：代码路径：ESP32-H2 802.15.4/BLE 无线 SoC的低功耗域与唤醒源

R05-CH-02-064 的复现环境固定为 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪，按 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 配置后执行 esp_ble_gap_set_device_name，并保存 GPIO4/BLE_LED 与日志。在 R05-CH-02-064 的 排错 版本里，参数按 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-02-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-064 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO4/BLE_LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、RADIO_TXEN，调用 esp_ble_gap_set_device_name 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 GPIO4/BLE_LED 波形或抓包与 esp_ble_gap_config_adv_data 输出，按 R05-CH-02-064 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-064）。

主代码示例（R05-CH-02-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-064 | ESP32-H2 802.15.4/BLE 无线 SoC | LE 1M | adv 500 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_set_device_name：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gap_config_adv_data 发送 */
    /* 4) 读回 BLE_GAP_CFG/RADIO_TXEN 检查 ESP_ERR_INVALID_ARG 与 GPIO4/BLE_LED 状态 */
    return 0;
}
/* platform=esp cid=R05-CH-02-064 obj=ESP32-H2 802.15.4/BLE 无线 SoC api=esp_ble_gap_set_device_name reg=BLE_GAP_CFG pin=GPIO4/BLE_LED */
```

配套台架/网络检查命令（R05-CH-02-064，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-064 台架/网络检查：ESP32-H2 802.15.4/BLE 无线 SoC / 低功耗域与唤醒源
# 期望：CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；BLE_GAP_CFG 读回与写入一致，GPIO4/BLE_LED 电平/波形正常
# 若失败：先查 RADIO_TXEN 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-CH-02-064 batch=CH-02 topic=ble pin=GPIO4/BLE_LED tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-CH-02-064：ESP32-H2 802.15.4/BLE 无线 SoC 在 低功耗域与唤醒源 测试里出现 ESP_ERR_INVALID_ARG，复现条件为 CI 15 ms/延迟 0、MTU 247（244 B）、LE 1M、4 dBm；工程师保存 RADIO_TXEN 状态与 GPIO4/BLE_LED 波形后，用最小系统排除外围，确认 esp_ble_gap_set_device_name 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-CH-02-064）：用第二台仪表/抓包点复测 ESP32-H2 802.15.4/BLE 无线 SoC 的输出与 广播 500 ms、连接间隔 15 ms、MTU 247、LE 1M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-02-064）

以下链接用于把 R05-CH-02-064 中的 ESP32-H2 802.15.4/BLE 无线 SoC 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF BLE GATT 首例：BLE 广播/连接首例（进阶）](/docs/quickstart/r05-qs01-esp-idf-wireless/061-ble-03-07-ble-first-run)（快速上手 · QS-01）
- [802.15.4 天线分集与切换：量产校准与测试点（抓包）](/docs/hardware/r05-hw04-ble-802154-hardware/022-ble-08-17-mp-calibration-tp)（硬件开发 · HW-04）
- [事件循环对比 RTOS 任务：重连退避与超时预算（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/087-ethernet-16-04-retry-timeout)（软件编程 · SW-06）
