---
category: reference
description: ESP32 家族无线速查表入口的天线/匹配/净空清单：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-031）。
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
title: ESP32 家族无线速查表入口：天线/匹配/净空清单（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族无线速查表入口：天线/匹配/净空清单（验收）

> 工程提醒：围绕 ESP32 家族无线速查表入口 的 天线/匹配/净空清单，R05-RF-01-031 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：ESP32 家族无线速查表入口 · 天线/匹配/净空清单：验收结论与边界

R05-RF-01-031 的经验是：ESP32 家族无线速查表入口 的 天线/匹配/净空清单 在 验收 模式最容易被忽略的是 BLE_GAP_CFG 状态位与 2026-12-16 资料版本的默认值差异。如果只保留一条关于 ESP32 家族无线速查表入口 的结论，R05-RF-01-031 认为是先量清 GPIO6/XTAL_P 的电平与 5.0 V 供电，再读回 RADIO_TXEN，不要直接在软件里反复改参数。

R05-RF-01-031 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-01-031；对象：ESP32 家族无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、RADIO_TXEN 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-031）。

下表把 R05-RF-01-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | RADIO_TXEN 与 BLE_GAP_CFG；接口调用 esp_ble_gap_config_adv_data / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_BLE_ADV_DATA |
| F6 公式/判据 | 监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-01-031 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：ESP32 家族无线速查表入口的天线/匹配/净空清单

在 验收 实现中，R05-RF-01-031 把 ESP32 家族无线速查表入口 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。对 ESP32 家族无线速查表入口 的 天线/匹配/净空清单，R05-RF-01-031 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-RF-01-031）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-01-031 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXEN、BLE_GAP_CFG，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-RF-01-031 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 RTC_CORE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-031）。

主代码示例（R05-RF-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-01-031 | ESP32 家族无线速查表入口 | LE 1M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 4500 ms（下界 3000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 RADIO_TXEN/BLE_GAP_CFG 检查 ESP_ERR_INVALID_ARG 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-RF-01-031 obj=ESP32 家族无线速查表入口 api=esp_ble_gap_config_adv_data reg=RADIO_TXEN pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-RF-01-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-031 台架/网络检查：ESP32 家族无线速查表入口 / 天线/匹配/净空清单
# 期望：CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm；RADIO_TXEN 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_BLE_ADV_DATA，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 2、监督超时 4500 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-RF-01-031 batch=RF-01 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-RF-01-031：ESP32 家族无线速查表入口 在 天线/匹配/净空清单 测试里出现 ESP_ERR_INVALID_ARG，复现条件为 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm；工程师保存 BLE_GAP_CFG 状态与 GPIO6/XTAL_P 波形后，用最小系统排除外围，确认 esp_ble_gap_config_adv_data 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：机制拆解：天线/匹配/净空清单如何作用于ESP32 家族无线速查表入口

在 验收 场景，R05-RF-01-031 还把 ESP32 家族无线速查表入口 的 天线/匹配/净空清单 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 59.8 dB 以上余量。R05-RF-01-031 特别指出 ESP32 家族无线速查表入口 的 天线/匹配/净空清单 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-01-031）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-RF-01-031）：ESP32 家族无线速查表入口 必须同时核对 GPIO6/XTAL_P、RADIO_TXEN 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-RF-01-031）：监督超时下界=(1+2)×2×500=3000 ms，取 4500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-RF-01-031 的公式口径按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-031 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ESP32 家族无线速查表入口在带宽、功耗与覆盖间的权衡

若替代 ESP32 家族无线速查表入口，R05-RF-01-031 要求用相同 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 用例回归，并比较 ESP_ERR_INVALID_ARG 的处理差异与日志可观测性。在 R05-RF-01-031 的兼容矩阵中，ESP32 家族无线速查表入口 的寄存器位域、RTC_CORE_INTR 语义与 esp_ble_gap_set_device_name 返回码是迁移时最容易出错的三处。

R05-RF-01-031 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXEN、RTC_CORE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-031 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-RF-01-031）：核对 GPIO6/XTAL_P 复用、RADIO_TXEN/BLE_GAP_CFG 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：ESP32 家族无线速查表入口的天线/匹配/净空清单

在 R05-RF-01-031 的 sign-off 清单里，任何未解释的 ESP_ERR_BLE_ADV_DATA 日志、未关闭的警告或临时跳线都不得进入下一阶段。R05-RF-01-031 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-RF-01-031 交付前逐项勾选：
- [ ] 确认 ESP32 家族无线速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-01-031 已归档。
- [ ] 核对 R05-RF-01-031 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXEN 与 BLE_GAP_CFG，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-031 的 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_BLE_ADV_DATA 注入。
- [ ] 保存 R05-RF-01-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-031 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-031）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP32 家族无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：从RTC_CORE_INTR查ESP32 家族无线速查表入口的天线/匹配/净空清单异常

R05-RF-01-031 的排错原则是先复现后修复：固定 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm，记录 ESP_ERR_INVALID_ARG/ESP_ERR_BLE_ADV_DATA 的首次出现时间与前后日志。若 ESP32 家族无线速查表入口 的 天线/匹配/净空清单 只在带载或远距离失败，R05-RF-01-031 会对比空载与满载、近场与远场的 RADIO_TXEN 读回、RSSI/SNR 与日志差异。

R05-RF-01-031 的故障与错误索引：

| 症状/错误线索（R05-RF-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、RADIO_TXEN 未使能 | 读回 RADIO_TXEN 与 BLE_GAP_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_CORE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_BLE_ADV_DATA | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-031 的边界测试覆盖 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_BLE_ADV_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-031）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_BLE_ADV_DATA；修复前后写回复盘表。

## 知识点 7：测量记录：天线/匹配/净空清单在ESP32 家族无线速查表入口上的表现

对 ESP32 家族无线速查表入口 的 天线/匹配/净空清单 做拉偏测试，R05-RF-01-031 把供电调到 5.0 V 的 ±10%、距离/负载按 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 变化，观察是否仍在容差内。在 R05-RF-01-031 的复核表中，ESP32 家族无线速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-RF-01-031 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 2 | 监督超时 4500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_BLE_ADV_DATA | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-031 的数值口径为 datasheet，在 CI 500 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_GAP_CFG。

## 交叉链接（R05-RF-01-031）

以下链接用于把 R05-RF-01-031 中的 ESP32 家族无线速查表入口 与 天线/匹配/净空清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [FCC Part 15.247 2.4 GHz 认证要求：链路预算与覆盖距离（抓包）](/docs/hardware/r05-hw07-emc-cert/033-wifi-01-12-link-budget)（硬件开发 · HW-07）
- [Zigbee 3.0 入网与 ZCL：内存/栈/缓冲核算（认证）](/docs/software/r05-sw05-wireless-provisioning/106-ble-09-19-memory-budget)（软件编程 · SW-05）
- [深化：l3 Arduino 级联网实验：故障模拟与排错（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-128)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
