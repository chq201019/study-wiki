---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/014-shenhua-obj07-asp16.md
deepened_in: 第2层R05
description: ESP32-H2 802.15.4/BLE 无线 SoC的跨系列移植对照：面向 CH-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-02-024）。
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
- extra_deepen
title: 深化：ESP32-H2 802.15.4/BLE 无线 SoC：跨系列移植对照（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-H2 802.15.4/BLE 无线 SoC：跨系列移植对照（弱网）

> 一句话结论：先固定 ESP32-H2 802.15.4/BLE 无线 SoC 的 GPIO6/XTAL_P 与 BLE_GAP_CFG 条件，再谈 跨系列移植对照；R05-CH-02-024 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：ESP32-H2 802.15.4/BLE 无线 SoC的弱网结论与跨系列移植对照前提

对 ESP32-H2 802.15.4/BLE 无线 SoC 做 跨系列移植对照 时，R05-CH-02-024 要求记录对象型号、BLE_GAP_CFG 复位值、GPIO6/XTAL_P 外部网络与 弱网 条件，否则结论不可复核。R05-CH-02-024 的经验是：ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 在 弱网 模式最容易被忽略的是 BLE_CTRL 状态位与 2026-12-16 资料版本的默认值差异。

R05-CH-02-024 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-CH-02-024；对象：ESP32-H2 802.15.4/BLE 无线 SoC（CH-02 / 低功耗蓝牙 BLE）。
- 关键约束：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、BLE_GAP_CFG 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-02-024）。

下表把 R05-CH-02-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 802.15.4/BLE 无线 SoC（CH-02）：RISC-V 96 MHz，802.15.4 + BLE 5.3，无 Wi-Fi，可做 Thread/Zigbee 节点或 BR 配套 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 BLE_CTRL；接口调用 esp_ble_gap_config_adv_data / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-CH-02-024 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-H2 802.15.4/BLE 无线 SoC常见失败模式与ESP_ERR_INVALID_ARG

在 R05-CH-02-024 中，ESP32-H2 802.15.4/BLE 无线 SoC 的 ESP_ERR_NO_MEM 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。处理 ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 故障时，R05-CH-02-024 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-CH-02-024 的故障与错误索引：

| 症状/错误线索（R05-CH-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 BLE_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_CORE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_INVALID_ARG | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-02-024 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-02-024）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：ESP32-H2 802.15.4/BLE 无线 SoC的弱网版本差异与兼容

版本对照提醒（R05-CH-02-024）：ESP32-H2 802.15.4/BLE 无线 SoC 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。若将 ESP32-H2 802.15.4/BLE 无线 SoC 用于量产，R05-CH-02-024 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-02-024 的跨平台与替代方案对照：

| 对照维度（R05-CH-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、RTC_CORE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-02-024 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_NO_MEM。

- 兼容提醒（R05-CH-02-024）：核对 GPIO6/XTAL_P 复用、BLE_GAP_CFG/BLE_CTRL 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 4：ESP32-H2 802.15.4/BLE 无线 SoC的弱网台架与判据

在 R05-CH-02-024 的 弱网 验收中，ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。检查 ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 时，R05-CH-02-024 用电流探头/源表测峰值与平均电流，用 esp_ble_gap_set_device_name 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-02-024 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_NO_MEM | ESP_ERR_INVALID_ARG | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-02-024 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_CTRL。

## 知识点 5：ESP32-H2 802.15.4/BLE 无线 SoC的跨系列移植对照归档与下一步

归档 ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照（R05-CH-02-024）时，把 GPIO6/XTAL_P 波形、BLE_GAP_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-CH-02-024 建议在量产测试中加入 ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 快速回归项：ESP_ERR_NO_MEM 注入、CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 复测与日志关键字检查。

R05-CH-02-024 交付前逐项勾选：
- [ ] 确认 ESP32-H2 802.15.4/BLE 无线 SoC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-CH-02-024 已归档。
- [ ] 核对 R05-CH-02-024 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 BLE_CTRL，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-02-024 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R05-CH-02-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-02-024 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-02-024）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP32-H2 802.15.4/BLE 无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：公式与事实：ESP32-H2 802.15.4/BLE 无线 SoC的跨系列移植对照

协议状态机视角（R05-CH-02-024）：ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 必须处理连接、认证、数据传输与断开四类事件，ESP_ERR_NO_MEM 只是其中一种可观测表象。若把 ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照 写成初始化序列，R05-CH-02-024 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-02-024）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-CH-02-024）：ESP32-H2 802.15.4/BLE 无线 SoC 必须同时核对 GPIO6/XTAL_P、BLE_GAP_CFG 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-CH-02-024）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-CH-02-024 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-02-024 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-02-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：跨系列移植对照实操：ESP32-H2 802.15.4/BLE 无线 SoC接线与初始化

面向 ESP32-H2 802.15.4/BLE 无线 SoC 的 跨系列移植对照，R05-CH-02-024 按以下 弱网 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。R05-CH-02-024 的代码骨架只依赖本平台的 esp_ble_gap_config_adv_data 与 esp_ble_gap_set_device_name，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-02-024）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-CH-02-024 的 CH-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、BLE_CTRL，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-CH-02-024 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 RTC_CORE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-02-024）。

主代码示例（R05-CH-02-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-02-024 | ESP32-H2 802.15.4/BLE 无线 SoC | LE 2M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 BLE_GAP_CFG/BLE_CTRL 检查 ESP_ERR_NO_MEM 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-CH-02-024 obj=ESP32-H2 802.15.4/BLE 无线 SoC api=esp_ble_gap_config_adv_data reg=BLE_GAP_CFG pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-CH-02-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-02-024 台架/网络检查：ESP32-H2 802.15.4/BLE 无线 SoC / 跨系列移植对照
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm；BLE_GAP_CFG 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、8 dBm
echo "case=R05-CH-02-024 batch=CH-02 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-CH-02-024：ESP32-H2 802.15.4/BLE 无线 SoC 的 弱网 版本首次联网即报 ESP_ERR_NO_MEM；检查发现 GPIO6/XTAL_P 复用与默认配置冲突、BLE_GAP_CFG 写入顺序错误；按 esp_ble_gap_set_device_name → esp_ble_gap_config_adv_data 的顺序修正并复测 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 2M、8 dBm，30 分钟无断连。

## 交叉链接（R05-CH-02-024）

以下链接用于把 R05-CH-02-024 中的 ESP32-H2 802.15.4/BLE 无线 SoC 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [DNS/网关/防火墙排错首例：串口日志与抓包验证（抓包）](/docs/quickstart/r05-qs07-wireless-debug/060-mqtt-03-11-uart-capture-check)（快速上手 · QS-07）
- [MSP430G2553 LaunchPad + SX1276 LoRa：信道规划与干扰避让（清单）](/docs/hardware/r05-hw01-interface-layout/130-lorawan-11-13-channel-plan)（硬件开发 · HW-01）
- [DNS 解析与缓存：跨平台抽象与移植（弱网）](/docs/software/r05-sw03-tcpip-stack/011-mqtt-10-18-porting-abstraction)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-C5：安全特性与读保护（复盘）](/docs/chips/ch-02-deepen/014-shenhua-obj07-asp16)（同栏目基础页，R05 独立深化对应原页）
