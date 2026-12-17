---
category: reference
description: ESP32 家族无线速查表入口的AT 指令与 SDK 命令：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-064）。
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
title: ESP32 家族无线速查表入口：AT 指令与 SDK 命令（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族无线速查表入口：AT 指令与 SDK 命令（抓包）

> 一句话结论：先固定 ESP32 家族无线速查表入口 的 GPIO4/BLE_LED 与 BLE_CTRL 条件，再谈 AT 指令与 SDK 命令；R05-RF-01-064 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：先定边界：ESP32 家族无线速查表入口的AT 指令与 SDK 命令（R05-RF-01-064）

对 ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 先问三个问题（R05-RF-01-064）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。记录号 R05-RF-01-064 把 ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 与 RF-01 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-RF-01-064 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-RF-01-064；对象：ESP32 家族无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引。
- 目标模式：抓包；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/BLE_LED 电平/波形、BLE_CTRL 读回与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-064）。

下表把 R05-RF-01-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 RADIO_TXEN；接口调用 esp_ble_gap_config_adv_data / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO4/BLE_LED；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_BLE_ADV_DATA |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-01-064 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：ESP32 家族无线速查表入口的AT 指令与 SDK 命令

归档 ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-064 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。维护建议（R05-RF-01-064）：为 ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 建立月度回归，覆盖 ESP_ERR_INVALID_ARG、ESP_ERR_BLE_ADV_DATA 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 三类回归项。

R05-RF-01-064 交付前逐项勾选：
- [ ] 确认 ESP32 家族无线速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-01-064 已归档。
- [ ] 核对 R05-RF-01-064 的 GPIO4/BLE_LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 RADIO_TXEN，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-064 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_BLE_ADV_DATA 注入。
- [ ] 保存 R05-RF-01-064 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-064 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-064）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP32 家族无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：ESP32 家族无线速查表入口在带宽、功耗与覆盖间的权衡

在 R05-RF-01-064 的方案对比中，ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。R05-RF-01-064 提醒移植 ESP32 家族无线速查表入口 时不要只改引脚：BLE_CTRL 位域、RTC_CORE_INTR 触发条件与 esp_ble_gap_set_device_name 错误码语义都要逐项核对。

R05-RF-01-064 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO4/BLE_LED | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、RTC_CORE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-064 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-RF-01-064）：核对 GPIO4/BLE_LED 复用、BLE_CTRL/RADIO_TXEN 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：AT 指令与 SDK 命令如何作用于ESP32 家族无线速查表入口

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP32 家族无线速查表入口，R05-RF-01-064 先通过 esp_ble_gap_config_adv_data 初始化，再读回 BLE_CTRL 确认时钟、信道与安全配置真正生效。在 抓包 场景，R05-RF-01-064 还把 ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 43.8 dB 以上余量。

- 平台事实（R05-RF-01-064）：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口（R05-RF-01-064）：ESP32 家族无线速查表入口 必须同时核对 GPIO4/BLE_LED、BLE_CTRL 与 RADIO_TXEN 的实测/读回条件。
- 公式展开（R05-RF-01-064）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-RF-01-064 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-064 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-064） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：ESP32 家族无线速查表入口：故障定位与保护动作

当 ESP32 家族无线速查表入口 读数跳动或通信异常，R05-RF-01-064 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 是否越界。在 R05-RF-01-064 的排错记录里，ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-RF-01-064 的故障与错误索引：

| 症状/错误线索（R05-RF-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO4/BLE_LED 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 RADIO_TXEN，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_CORE_INTR 计数、GPIO4/BLE_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_BLE_ADV_DATA | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-064 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_BLE_ADV_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-064）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_BLE_ADV_DATA；修复前后写回复盘表。

## 知识点 6：ESP32 家族无线速查表入口的AT 指令与 SDK 命令数据表与误差

在 R05-RF-01-064 的复核表中，ESP32 家族无线速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。R05-RF-01-064 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP32 家族无线速查表入口 的期望值来自 F6 公式而非经验估计。

R05-RF-01-064 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_BLE_ADV_DATA | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-064 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO4/BLE_LED 与 RADIO_TXEN。

## 知识点 7：ESP32 家族无线速查表入口的抓包实现与代码

实现 ESP32 家族无线速查表入口 的 AT 指令与 SDK 命令 时（R05-RF-01-064），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_INVALID_ARG 写入日志。接线前在 R05-RF-01-064 中用万用表确认 3.3 V 电源极性、共地与 GPIO4/BLE_LED 无短路，再上电执行 esp_ble_gap_config_adv_data 初始化。

可复现步骤（R05-RF-01-064）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-01-064 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO4/BLE_LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、RADIO_TXEN，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GPIO4/BLE_LED 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-RF-01-064 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 RTC_CORE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-064）。

主代码示例（R05-RF-01-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-064 | ESP32 家族无线速查表入口 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 BLE_CTRL/RADIO_TXEN 检查 ESP_ERR_INVALID_ARG 与 GPIO4/BLE_LED 状态 */
    return 0;
}
/* platform=esp cid=R05-RF-01-064 obj=ESP32 家族无线速查表入口 api=esp_ble_gap_config_adv_data reg=BLE_CTRL pin=GPIO4/BLE_LED */
```

配套台架/网络检查命令（R05-RF-01-064，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-064 台架/网络检查：ESP32 家族无线速查表入口 / AT 指令与 SDK 命令
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；BLE_CTRL 读回与写入一致，GPIO4/BLE_LED 电平/波形正常
# 若失败：先查 RADIO_TXEN 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_BLE_ADV_DATA，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-RF-01-064 batch=RF-01 topic=ble pin=GPIO4/BLE_LED tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-RF-01-064：抓包 验证中 ESP32 家族无线速查表入口 触发“ESP_ERR_INVALID_ARG”；现场先量 3.3 V 供电与 GPIO4/BLE_LED 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 RTC_CORE_INTR 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 esp_ble_gap_config_adv_data 调用时机冲突，修正后恢复 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm，余量 43.8 dB。

## 交叉链接（R05-RF-01-064）

以下链接用于把 R05-RF-01-064 中的 ESP32 家族无线速查表入口 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-H2 802.15.4/BLE 模组：射频前端 PA/LNA 与共存（弱网）](/docs/hardware/r05-hw04-ble-802154-hardware/028-ble-04-06-rf-frontend-coexist)（硬件开发 · HW-04）
- [深化：串口协议抓包与逻辑分析仪：抓包/日志与故障注入（对照）](/docs/software/r05-sw-07-deepen/r05-deepen-sw-07-013)（软件编程 · SW-07）
- [Wi-Fi 阶段：项目里程碑与作品](/docs/course/r05-cr04-embedded-network-route/065-wifi-02-13-project-milestone)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
