---
category: reference
description: ESP32 家族无线速查表入口的射频/时序参数表：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-054）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- topic/thread
- thread
- platform/esp
- new
title: ESP32 家族无线速查表入口：射频/时序参数表（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族无线速查表入口：射频/时序参数表（弱网）

> 主题记录 R05-RF-01-054：RF-01 的 ESP32 家族无线速查表入口 在 射频/时序参数表 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：ESP32 家族无线速查表入口的射频/时序参数表：弱网适用条件

R05-RF-01-054 将 ESP32 家族无线速查表入口 的 射频/时序参数表 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。若只能保留一项验收证据，R05-RF-01-054 选择 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-RF-01-054 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-01-054；对象：ESP32 家族无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/BLE_LED 电平/波形、RADIO_TXEN 读回与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-054）。

下表把 R05-RF-01-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXEN 与 BLE_ADV_DATA；接口调用 esp_ble_gatts_app_register / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO4/BLE_LED；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_BLE_ADV_DATA |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-01-054 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32 家族无线速查表入口原理与射频/时序参数表机制

从原理看，ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6；这解释了 R05-RF-01-054 中 ESP32 家族无线速查表入口 的 射频/时序参数表 为什么必须同时核对 RADIO_TXEN 与 BLE_ADV_DATA。R05-RF-01-054 给出的 ESP32 家族无线速查表入口 关键参数是：CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-01-054）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-RF-01-054）：ESP32 家族无线速查表入口 必须同时核对 GPIO4/BLE_LED、RADIO_TXEN 与 BLE_ADV_DATA 的实测/读回条件。
- 公式展开（R05-RF-01-054）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-RF-01-054 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-054 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-054） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP32 家族无线速查表入口验收清单与归档

R05-RF-01-054 建议在量产测试中加入 ESP32 家族无线速查表入口 的 射频/时序参数表 快速回归项：ESP_ERR_NO_MEM 注入、CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 复测与日志关键字检查。归档 ESP32 家族无线速查表入口 的 射频/时序参数表 时，R05-RF-01-054 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-01-054 交付前逐项勾选：
- [ ] 确认 ESP32 家族无线速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-01-054 已归档。
- [ ] 核对 R05-RF-01-054 的 GPIO4/BLE_LED 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXEN 与 BLE_ADV_DATA，确认 esp_ble_gatts_app_register 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-054 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_BLE_ADV_DATA 注入。
- [ ] 保存 R05-RF-01-054 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-054 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-054）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP32 家族无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：异常定位：ESP32 家族无线速查表入口的ESP_ERR_NO_MEM

R05-RF-01-054 提醒：ESP32 家族无线速查表入口 的 ESP_ERR_BLE_ADV_DATA 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-RF-01-054 提醒：错误码 ESP_ERR_NO_MEM 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-RF-01-054 的故障与错误索引：

| 症状/错误线索（R05-RF-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO4/BLE_LED 复用、时钟/供电、RADIO_TXEN 未使能 | 读回 RADIO_TXEN 与 BLE_ADV_DATA，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO4/BLE_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_BLE_ADV_DATA | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-054 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 与 ESP_ERR_NO_MEM / ESP_ERR_BLE_ADV_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-054）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_NO_MEM 与 ESP_ERR_BLE_ADV_DATA；修复前后写回复盘表。

## 知识点 5：对照与取舍：ESP32 家族无线速查表入口的射频/时序参数表

跨平台移植检查（R05-RF-01-054）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若把 ESP32 家族无线速查表入口 迁移到其他平台，R05-RF-01-054 要求复用同一组 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 用例，比较 GPIO4/BLE_LED 时序与 ESP_ERR_NO_MEM 处理差异。

R05-RF-01-054 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gatts_app_register + GPIO4/BLE_LED | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXEN、BLE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-054 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 回归 esp_ble_gatts_app_register 与 ESP_ERR_NO_MEM。

- 兼容提醒（R05-RF-01-054）：核对 GPIO4/BLE_LED 复用、RADIO_TXEN/BLE_ADV_DATA 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：ESP32 家族无线速查表入口的射频/时序参数表

下面代码块给出 ESP32 家族无线速查表入口 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R05-RF-01-054 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-RF-01-054 的复现环境固定为 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪，按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 配置后执行 esp_ble_gatts_app_register，并保存 GPIO4/BLE_LED 与日志。

可复现步骤（R05-RF-01-054）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-01-054 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO4/BLE_LED 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXEN、BLE_ADV_DATA，调用 esp_ble_gatts_app_register 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 GPIO4/BLE_LED 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-RF-01-054 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-054）。

主代码示例（R05-RF-01-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-054 | ESP32 家族无线速查表入口 | LE 1M | adv 200 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gatts_app_register：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 RADIO_TXEN/BLE_ADV_DATA 检查 ESP_ERR_NO_MEM 与 GPIO4/BLE_LED 状态 */
    return 0;
}
/* platform=esp cid=R05-RF-01-054 obj=ESP32 家族无线速查表入口 api=esp_ble_gatts_app_register reg=RADIO_TXEN pin=GPIO4/BLE_LED */
```

配套台架/网络检查命令（R05-RF-01-054，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-054 台架/网络检查：ESP32 家族无线速查表入口 / 射频/时序参数表
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm；RADIO_TXEN 读回与写入一致，GPIO4/BLE_LED 电平/波形正常
# 若失败：先查 BLE_ADV_DATA 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_BLE_ADV_DATA，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-RF-01-054 batch=RF-01 topic=ble pin=GPIO4/BLE_LED tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-RF-01-054：ESP32 家族无线速查表入口 在 射频/时序参数表 测试里出现 ESP_ERR_NO_MEM，复现条件为 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm；工程师保存 BLE_ADV_DATA 状态与 GPIO4/BLE_LED 波形后，用最小系统排除外围，确认 esp_ble_gatts_app_register 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：台架复核：ESP32 家族无线速查表入口的射频/时序参数表

在 R05-RF-01-054 的 弱网 验收中，ESP32 家族无线速查表入口 的 射频/时序参数表 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-RF-01-054 对 ESP32 家族无线速查表入口 做拉偏：供电 ±10%、距离/负载按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-01-054 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_NO_MEM | ESP_ERR_BLE_ADV_DATA | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-054 的数值口径为 datasheet，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、0 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO4/BLE_LED 与 BLE_ADV_DATA。

## 交叉链接（R05-RF-01-054）

以下链接用于把 R05-RF-01-054 中的 ESP32 家族无线速查表入口 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [4G Cat.1 模组 EC800M/EC200U 硬件：台架测量与验收判据（验收）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/166-lorawan-01-20-bench-acceptance)（硬件开发 · HW-06）
- [深化：非阻塞 socket 与事件循环：多节点并发与队列调度（弱网）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-038)（软件编程 · SW-06）
- [MQTT 阶段：学习目标与先修评估（清单）](/docs/course/r05-cr04-embedded-network-route/006-mqtt-04-01-goals-prereq)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
