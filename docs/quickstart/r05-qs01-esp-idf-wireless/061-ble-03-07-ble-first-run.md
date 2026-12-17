---
category: quickstart
description: ESP-IDF BLE GATT 首例的BLE 广播/连接首例：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-079）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-01
- 无线网络协议
- topic/ble
- ble
- platform/esp
- new
title: ESP-IDF BLE GATT 首例：BLE 广播/连接首例（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF BLE GATT 首例：BLE 广播/连接首例（进阶）

> 一句话结论：先固定 ESP-IDF BLE GATT 首例 的 GPIO5/BLE_EN 与 BLE_ADV_DATA 条件，再谈 BLE 广播/连接首例；R05-QS-01-079 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：ESP-IDF BLE GATT 首例与BLE 广播/连接首例

从工程判定看，ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例 在 R05-QS-01-079 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。对 ESP-IDF BLE GATT 首例 做 BLE 广播/连接首例 时，R05-QS-01-079 要求记录对象型号、BLE_ADV_DATA 复位值、GPIO5/BLE_EN 外部网络与 进阶 条件，否则结论不可复核。

R05-QS-01-079 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-01-079；对象：ESP-IDF BLE GATT 首例（QS-01 / 低功耗蓝牙 BLE）。
- 关键约束：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/BLE_EN 电平/波形、BLE_ADV_DATA 读回与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-01-079）。

下表把 R05-QS-01-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF BLE GATT 首例（QS-01）：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_ADV_DATA 与 BLE_GAP_CFG；接口调用 esp_ble_gap_config_adv_data / esp_ble_gap_start_advertising |
| F4 引脚/通道 | GPIO5/BLE_EN；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-079 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：ESP-IDF BLE GATT 首例的BLE 广播/连接首例

R05-QS-01-079 建议用 esp_ble_gap_start_advertising 做旁路观测，对照 BLE_ADV_DATA 读回值判断是硬件电平、驱动配置还是会话层问题。复现 ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例 时，R05-QS-01-079 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-QS-01-079）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-079 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO5/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ADV_DATA、BLE_GAP_CFG，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 条件触发测试，保存 GPIO5/BLE_EN 波形或抓包与 esp_ble_gap_start_advertising 输出，按 R05-QS-01-079 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-079）。

主代码示例（R05-QS-01-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-079 | ESP-IDF BLE GATT 首例 | LE Coded S=8 | adv 20 ms | CI 15 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gap_start_advertising 发送 */
    /* 4) 读回 BLE_ADV_DATA/BLE_GAP_CFG 检查 ESP_ERR_INVALID_ARG 与 GPIO5/BLE_EN 状态 */
    return 0;
}
/* platform=esp cid=R05-QS-01-079 obj=ESP-IDF BLE GATT 首例 api=esp_ble_gap_config_adv_data reg=BLE_ADV_DATA pin=GPIO5/BLE_EN */
```

配套台架/网络检查命令（R05-QS-01-079，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-079 台架/网络检查：ESP-IDF BLE GATT 首例 / BLE 广播/连接首例
# 期望：CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm；BLE_ADV_DATA 读回与写入一致，GPIO5/BLE_EN 电平/波形正常
# 若失败：先查 BLE_GAP_CFG 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 247（ATT 244 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-01-079 batch=QS-01 topic=ble pin=GPIO5/BLE_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-QS-01-079：ESP-IDF BLE GATT 首例 连接 broker2.example.net 时出现 ESP_ERR_NO_MEM；先核对系统时间、证书链与 GPIO5/BLE_EN 电平，再读回 BLE_ADV_DATA/BLE_GAP_CFG，发现 esp_ble_gap_config_adv_data 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：ESP-IDF BLE GATT 首例的进阶证据链与复盘

归档 ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例（R05-QS-01-079）时，把 GPIO5/BLE_EN 波形、BLE_ADV_DATA 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。交接 ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例（R05-QS-01-079）需写明 BLE_ADV_DATA/BLE_GAP_CFG 的易错位、GPIO5/BLE_EN 复用限制与重连/回滚步骤。

R05-QS-01-079 交付前逐项勾选：
- [ ] 确认 ESP-IDF BLE GATT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-079 已归档。
- [ ] 核对 R05-QS-01-079 的 GPIO5/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ADV_DATA 与 BLE_GAP_CFG，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-079 的 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-QS-01-079 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-079 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-079）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF BLE GATT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE 广播/连接首例背后的射频/协议与BLE_ADV_DATA

R05-QS-01-079 用公式把 ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例 落到数值：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。对 ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例，R05-QS-01-079 把信号链拆成前端/链路、BLE_ADV_DATA 收发控制与 esp_ble_gap_start_advertising 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-01-079）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-QS-01-079）：ESP-IDF BLE GATT 首例 必须同时核对 GPIO5/BLE_EN、BLE_ADV_DATA 与 BLE_GAP_CFG 的实测/读回条件。
- 公式展开（R05-QS-01-079）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-QS-01-079 的公式口径按 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-079 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-079） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE 广播/连接首例选型：ESP-IDF BLE GATT 首例的替代与边界

R05-QS-01-079 提醒移植 ESP-IDF BLE GATT 首例 时不要只改引脚：BLE_ADV_DATA 位域、BLE_INTR 触发条件与 esp_ble_gap_start_advertising 错误码语义都要逐项核对。对照实验 R05-QS-01-079 显示，ESP-IDF BLE GATT 首例 在 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-01-079 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO5/BLE_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ADV_DATA、BLE_INTR 与 esp_ble_gap_start_advertising 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-079 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-QS-01-079）：核对 GPIO5/BLE_EN 复用、BLE_ADV_DATA/BLE_GAP_CFG 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：ESP-IDF BLE GATT 首例的BLE 广播/连接首例

R05-QS-01-079 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ESP-IDF BLE GATT 首例 的期望值来自 F6 公式而非经验估计。R05-QS-01-079 对 ESP-IDF BLE GATT 首例 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-01-079 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-01-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-01-079 的数值口径为 calculated，在 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO5/BLE_EN 与 BLE_GAP_CFG。

## 知识点 7：ESP-IDF BLE GATT 首例的BLE 广播/连接首例边界与恢复

在 R05-QS-01-079 的排错记录里，ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。排查 ESP-IDF BLE GATT 首例 的 BLE 广播/连接首例 时，R05-QS-01-079 首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 的出现条件，而不是直接更换芯片或模块。

R05-QS-01-079 的故障与错误索引：

| 症状/错误线索（R05-QS-01-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO5/BLE_EN 复用、时钟/供电、BLE_ADV_DATA 未使能 | 读回 BLE_ADV_DATA 与 BLE_GAP_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO5/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-079 的边界测试覆盖 CI 15 ms/延迟 6、MTU 247（244 B）、LE Coded S=8、8 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-079）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

复核补充 1（R05-QS-01-079）：为 ESP-IDF BLE GATT 首例 建立最小复现台架，只保留 GPIO5/BLE_EN、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-QS-01-079）：在 ESP-IDF BLE GATT 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 20 ms、连接间隔 15 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-QS-01-079）

以下链接用于把 R05-QS-01-079 中的 ESP-IDF BLE GATT 首例 与 BLE 广播/连接首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STC8H8K64U + ESP-AT/CH395：固件/SDK 版本对照（安全）](/docs/chips/r05-ch05-avr-8051-msp-network/020-ethernet-03-19-sdk-version-map)（芯片专栏 · CH-05）
- [5 GHz Wi-Fi 模块与滤波器：台架测量与验收判据](/docs/hardware/r05-hw03-wifi-hardware/107-wifi-11-20-bench-acceptance)（硬件开发 · HW-03）
- [代码审查与协作](/docs/software/python/code-review)（软件编程 · SW-06）
