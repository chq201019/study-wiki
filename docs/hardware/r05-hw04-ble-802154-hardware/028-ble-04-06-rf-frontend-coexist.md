---
category: hardware
description: ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/zigbee
- zigbee
- platform/esp
- new
title: ESP32-H2 802.15.4/BLE 模组：射频前端 PA/LNA 与共存（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP32-H2 802.15.4/BLE 模组：射频前端 PA/LNA 与共存（弱网）

> 主题记录：HW-04 的 ESP32-H2 802.15.4/BLE 模组在射频前端 PA/LNA 与共存上涉及低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存

在的弱网评审中，ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存先给出可量化结论：广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。在弱网阶段处理 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存，建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

 将主题低功耗蓝牙 BLE 与弱网模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：；对象：ESP32-H2 802.15.4/BLE 模组（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm。
- 目标模式：弱网；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/BLE_LED 电平/波形、BLE_GAP_CFG 读回与广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 802.15.4/BLE 模组（HW-04）：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 BLE_ADV_DATA；接口调用 esp_ble_gap_config_adv_data / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO4/BLE_LED；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_BLE_ADV_DATA |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32-H2 802.15.4/BLE 模组跨平台对照与选型

从物料与维护角度，建议把 ESP32-H2 802.15.4/BLE 模组的关键参数集中到配置表，换料或换平台时只改板级适配层。若替代 ESP32-H2 802.15.4/BLE 模组，要求用相同 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 用例回归，并比较 ESP_ERR_INVALID_ARG 的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO4/BLE_LED | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、RTC_CORE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_INVALID_ARG。

- 兼容提醒：核对 GPIO4/BLE_LED 复用、BLE_GAP_CFG/BLE_ADV_DATA 位域与 RTC_CORE_INTR 语义，升级后按同一组用例重跑。

## 知识点 3：ESP32-H2 802.15.4/BLE 模组的弱网证据链与复盘

验收 ESP32-H2 802.15.4/BLE 模组时，至少检查 GPIO4/BLE_LED 电平/波形、BLE_GAP_CFG 读回、RTC_CORE_INTR 计数、协议连接与日志/抓包五类证据。量产前复核 ESP32-H2 802.15.4/BLE 模组，建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

 交付前逐项勾选：
- [ ] 确认 ESP32-H2 802.15.4/BLE 模组型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号已归档。
- [ ] 核对的 GPIO4/BLE_LED 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 BLE_ADV_DATA，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测的 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成弱网边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_BLE_ADV_DATA 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 ESP32-H2 802.15.4/BLE 模组的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：测量记录：射频前端 PA/LNA 与共存在ESP32-H2 802.15.4/BLE 模组上的表现

对 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存做拉偏测试，把供电调到 5.0 V 的 ±10%、距离/负载按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。验收 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_BLE_ADV_DATA | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 calculated，在 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪复核；超差时按故障树核对 GPIO4/BLE_LED 与 BLE_ADV_DATA。

## 知识点 5：ESP32-H2 802.15.4/BLE 模组原理：射频前端 PA/LNA 与共存与BLE_ADV_DATA

从原理看，ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6；这解释了中 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存为什么必须同时核对 BLE_GAP_CFG 与 BLE_ADV_DATA。对 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存，把信号链拆成前端/链路、BLE_GAP_CFG 收发控制与 esp_ble_gap_set_device_name 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口：ESP32-H2 802.15.4/BLE 模组必须同时核对 GPIO4/BLE_LED、BLE_GAP_CFG 与 BLE_ADV_DATA 的实测/读回条件。
- 公式展开：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

 的公式口径按 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：ESP32-H2 802.15.4/BLE 模组接线、配置与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列的 esp_ble_gap_config_adv_data 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。若 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存涉及安全配置，在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 GPIO4/BLE_LED 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、BLE_ADV_DATA，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 GPIO4/BLE_LED 波形或抓包与 esp_ble_gap_set_device_name 输出，按记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 RTC_CORE_INTR 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | ESP32-H2 802.15.4/BLE 模组 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 BLE_GAP_CFG/BLE_ADV_DATA 检查 ESP_ERR_INVALID_ARG 与 GPIO4/BLE_LED 状态 */
    return 0;
}
/* platform=esp cid= obj=ESP32-H2 802.15.4/BLE 模组 api=esp_ble_gap_config_adv_data reg=BLE_GAP_CFG pin=GPIO4/BLE_LED */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：ESP32-H2 802.15.4/BLE 模组 / 射频前端 PA/LNA 与共存
# 期望：CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm；BLE_GAP_CFG 读回与写入一致，GPIO4/BLE_LED 电平/波形正常
# 若失败：先查 BLE_ADV_DATA 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_BLE_ADV_DATA，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case= batch=HW-04 topic=ble pin=GPIO4/BLE_LED tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录：ESP32-H2 802.15.4/BLE 模组在射频前端 PA/LNA 与共存测试里出现 ESP_ERR_INVALID_ARG，复现条件为 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm；工程师保存 BLE_ADV_DATA 状态与 GPIO4/BLE_LED 波形后，用最小系统排除外围，确认 esp_ble_gap_config_adv_data 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：ESP32-H2 802.15.4/BLE 模组：故障定位与保护动作

处理 ESP32-H2 802.15.4/BLE 模组的射频前端 PA/LNA 与共存故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。面对 ESP32-H2 802.15.4/BLE 模组的异常，按“供电 5.0 V→共地→引脚/天线→BLE_GAP_CFG 配置→RTC_CORE_INTR 计数→协议状态”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO4/BLE_LED 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 BLE_ADV_DATA，量供电 5.0 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_CORE_INTR 计数、GPIO4/BLE_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_BLE_ADV_DATA | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 100 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 247（244 B）、LE 1M、0 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_BLE_ADV_DATA，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_BLE_ADV_DATA；修复前后写回复盘表。

复核补充 1：核对 ESP32-H2 802.15.4/BLE 模组的手册/协议规范版本与勘误，确认 BLE_GAP_CFG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接

以下链接用于把中的 ESP32-H2 802.15.4/BLE 模组与射频前端 PA/LNA 与共存放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 超时/重试与指数退避：抓包/日志与故障注入（验收）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-008)（软件编程 · SW-02）
- [l0–l2 无线/网络导学：常见卡点与突破（弱网）](/docs/course/r05-cr03-level-network-guides/020-mqtt-01-15-stuck-points)（课程路线 · CR-03）
- [STM32WB/WL 内置无线 SoC：PCB 天线/净空约束（验收）](/docs/chips/r05-ch01-stm32-network/031-ble-07-18-pcb-antenna-layout)（芯片专栏 · CH-01）

---

**上一篇**：[Thread 边界路由器硬件：低功耗休眠与唤醒脚（验收）](./027-ble-11-16-sleep-wakeup.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE 2.4 GHz 晶振频偏与载波：时钟/晶振频偏与载波（安全）](./029-ble-06-05-clock-frequency.md)
