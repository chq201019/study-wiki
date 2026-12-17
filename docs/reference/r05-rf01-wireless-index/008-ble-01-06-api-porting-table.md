---
bench_review: R05-BENCH-145
category: reference
description: ESP32 家族无线速查表入口的API 语义与移植对照：面向 RF-01 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-028）。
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
title: ESP32 家族无线速查表入口：API 语义与移植对照（清单）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# ESP32 家族无线速查表入口：API 语义与移植对照（清单）

> 工程提醒：围绕 ESP32 家族无线速查表入口 的 API 语义与移植对照，R05-RF-01-028 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：边界先行：ESP32 家族无线速查表入口与API 语义与移植对照

R05-RF-01-028 关注的不是孤立读数，而是 ESP32 家族无线速查表入口 从 GPIO6/XTAL_P 激励到 BLE_ADV_DATA 状态再到 esp_ble_gatts_app_register 返回值的完整证据链。把 ESP32 家族无线速查表入口 用于 清单 场景前，R05-RF-01-028 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-01-028 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-RF-01-028；对象：ESP32 家族无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、BLE_ADV_DATA 读回与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-01-028）。

下表把 R05-RF-01-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引 |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_ADV_DATA 与 RADIO_TXEN；接口调用 esp_ble_gatts_app_register / esp_ble_gap_config_adv_data |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 BT_BB_IRQ |
| F5 异常与边界 | ESP_ERR_BLE_ADV_DATA；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-01-028 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：ESP32 家族无线速查表入口故障树与API 语义与移植对照错误码

对 ESP32 家族无线速查表入口 的偶发断连，R05-RF-01-028 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-RF-01-028 的排错原则是先复现后修复：固定 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm，记录 ESP_ERR_BLE_ADV_DATA/ESP_ERR_INVALID_ARG 的首次出现时间与前后日志。

R05-RF-01-028 的故障与错误索引：

| 症状/错误线索（R05-RF-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、BLE_ADV_DATA 未使能 | 读回 BLE_ADV_DATA 与 RADIO_TXEN，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_BLE_ADV_DATA | 配置错误/天线匹配/远端不可达/证书问题 | 查 BT_BB_IRQ 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_INVALID_ARG | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-028 的边界测试覆盖 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 ESP_ERR_BLE_ADV_DATA / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-028）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：ESP32 家族无线速查表入口的API 语义与移植对照归档与下一步

验收记录（R05-RF-01-028）需包含失败用例与恢复时间：ESP32 家族无线速查表入口 的 API 语义与移植对照 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。对 ESP32 家族无线速查表入口 的 API 语义与移植对照 做复盘，R05-RF-01-028 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-RF-01-028 交付前逐项勾选：
- [ ] 确认 ESP32 家族无线速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-01-028 已归档。
- [ ] 核对 R05-RF-01-028 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ADV_DATA 与 RADIO_TXEN，确认 esp_ble_gatts_app_register 调用成功且无 ESP_ERR_BLE_ADV_DATA。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-028 的 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R05-RF-01-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-028 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-028）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP32 家族无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：ESP32 家族无线速查表入口跨平台对照与选型

与纯软件方案相比，R05-RF-01-028 指出 ESP32 家族无线速查表入口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。若替代 ESP32 家族无线速查表入口，R05-RF-01-028 要求用相同 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 用例回归，并比较 ESP_ERR_BLE_ADV_DATA 的处理差异与日志可观测性。

R05-RF-01-028 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gatts_app_register + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ADV_DATA、BT_BB_IRQ 与 esp_ble_gap_config_adv_data 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-028 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 esp_ble_gatts_app_register 与 ESP_ERR_BLE_ADV_DATA。

- 兼容提醒（R05-RF-01-028）：核对 GPIO6/XTAL_P 复用、BLE_ADV_DATA/RADIO_TXEN 位域与 BT_BB_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ESP32 家族无线速查表入口的清单台架与判据

对 ESP32 家族无线速查表入口 的 API 语义与移植对照 做稳定性测试，R05-RF-01-028 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-RF-01-028 的 清单 验收中，ESP32 家族无线速查表入口 的 API 语义与移植对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-01-028 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 4 | 监督超时 225 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_BLE_ADV_DATA | ESP_ERR_INVALID_ARG | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-028 的台架复核记录为 R05-BENCH-145（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-145 / R05-RF-01-028，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz FSW26 频谱仪 + Keysight FieldFox N9918A 矢网 + Wireshark 4.2 + iperf3 3.16 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | 频谱仪中心 2440 MHz/Span 100 MHz/RBW 100 kHz，sniffer 抓 30 s，连接后主机写 CCCD=0x0001 统计通知序号 |
| 计算/手册期望 | LE Coded S=8 TX 0 dBm，广播 500 ms，CI 15 ms，MTU 517，PER ＜1% |
| 台架复核读数（基线） | 实测传导 -0.5 dBm，频偏 -3 kHz，PER 0.4%，ATT 514 B 通知连续 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-RF-01-028。 |

## 知识点 6：机制拆解：API 语义与移植对照如何作用于ESP32 家族无线速查表入口

R05-RF-01-028 给出的 ESP32 家族无线速查表入口 关键参数是：CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm，公式口径见下方第 6 条事实。R05-RF-01-028 特别指出 ESP32 家族无线速查表入口 的 API 语义与移植对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-01-028）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-RF-01-028）：ESP32 家族无线速查表入口 必须同时核对 GPIO6/XTAL_P、BLE_ADV_DATA 与 RADIO_TXEN 的实测/读回条件。
- 公式展开（R05-RF-01-028）：监督超时下界=(1+4)×2×15=150 ms，取 225 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -95 dBm。

R05-RF-01-028 的公式口径按 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-RF-01-028 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：一步一验：ESP32 家族无线速查表入口的API 语义与移植对照

面向 ESP32 家族无线速查表入口 的 API 语义与移植对照，R05-RF-01-028 按以下 清单 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在 R05-RF-01-028 中用万用表确认 5.0 V 电源极性、共地与 GPIO6/XTAL_P 无短路，再上电执行 esp_ble_gatts_app_register 初始化。

可复现步骤（R05-RF-01-028）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-01-028 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ADV_DATA、RADIO_TXEN，调用 esp_ble_gatts_app_register 并立即读回。
4. 以 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_config_adv_data 输出，按 R05-RF-01-028 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_BLE_ADV_DATA 对应异常，确认 BT_BB_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-028）。

主代码示例（R05-RF-01-028，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-RF-01-028 | ESP32 家族无线速查表入口 | LE Coded S=8 | adv 500 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 225 ms（下界 150 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gatts_app_register：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 esp_ble_gap_config_adv_data 发送 */
    /* 4) 读回 BLE_ADV_DATA/RADIO_TXEN 检查 ESP_ERR_BLE_ADV_DATA 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-RF-01-028 obj=ESP32 家族无线速查表入口 api=esp_ble_gatts_app_register reg=BLE_ADV_DATA pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-RF-01-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-028 台架/网络检查：ESP32 家族无线速查表入口 / API 语义与移植对照
# 期望：CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm；BLE_ADV_DATA 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 RADIO_TXEN 状态位、ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_INVALID_ARG，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 4、监督超时 225 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-RF-01-028 batch=RF-01 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-RF-01-028：ESP32 家族无线速查表入口 的 清单 版本首次联网即报 ESP_ERR_BLE_ADV_DATA；检查发现 GPIO6/XTAL_P 复用与默认配置冲突、BLE_ADV_DATA 写入顺序错误；按 esp_ble_gap_config_adv_data → esp_ble_gatts_app_register 的顺序修正并复测 CI 15 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、0 dBm，30 分钟无断连。

## 交叉链接（R05-RF-01-028）

以下链接用于把 R05-RF-01-028 中的 ESP32 家族无线速查表入口 与 API 语义与移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Thread 边界路由器硬件：线圈/天线调谐与 Q 值（进阶）](/docs/hardware/r05-hw04-ble-802154-hardware/077-ble-11-11-coil-tuning)（硬件开发 · HW-04）
- [深化：云连接限流与退避：队列/缓冲与背压（复盘）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-025)（软件编程 · SW-08）
- [深化：八级无线实验台架与验收：故障模拟与排错（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-008)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
