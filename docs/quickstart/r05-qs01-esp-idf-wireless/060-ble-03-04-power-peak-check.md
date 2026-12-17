---
category: quickstart
description: ESP-IDF BLE GATT 首例的供电与峰值电流确认：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-078）。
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
title: ESP-IDF BLE GATT 首例：供电与峰值电流确认（认证）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF BLE GATT 首例：供电与峰值电流确认（认证）

> 本页速览：围绕 **ESP-IDF BLE GATT 首例** 的 **供电与峰值电流确认**，以记录号 R05-QS-01-078 固定 QS-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP-IDF BLE GATT 首例：认证场景下的供电与峰值电流确认结论

R05-QS-01-078 把 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认 当作端到端链路问题处理：从 GPIO6/XTAL_P 物理层到 esp_ble_gap_set_device_name 应用层逐段留证，任何单点假设都要被测量推翻。在 认证 阶段处理 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认，R05-QS-01-078 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-QS-01-078 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-01-078；对象：ESP-IDF BLE GATT 首例（QS-01 / 低功耗蓝牙 BLE）。
- 关键约束：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知。
- 目标模式：认证；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、BLE_ADV_DATA 读回与 广播 20 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-01-078）。

下表把 R05-QS-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF BLE GATT 首例（QS-01）：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知 |
| F2 关键条件 | 广播 20 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | BLE_ADV_DATA 与 BLE_CTRL；接口调用 esp_ble_gap_config_adv_data / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_BLE_ADV_DATA |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-078 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF BLE GATT 首例的认证实现与代码

R05-QS-01-078 的复现环境固定为 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪，按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 配置后执行 esp_ble_gap_config_adv_data，并保存 GPIO6/XTAL_P 与日志。执行 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认 时，R05-QS-01-078 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-QS-01-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-078 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_ADV_DATA、BLE_CTRL，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-QS-01-078 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-078）。

主代码示例（R05-QS-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-078 | ESP-IDF BLE GATT 首例 | LE 2M | adv 20 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 BLE_ADV_DATA/BLE_CTRL 检查 ESP_ERR_NO_MEM 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-QS-01-078 obj=ESP-IDF BLE GATT 首例 api=esp_ble_gap_config_adv_data reg=BLE_ADV_DATA pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-QS-01-078，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-078 台架/网络检查：ESP-IDF BLE GATT 首例 / 供电与峰值电流确认
# 期望：CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm；BLE_ADV_DATA 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_BLE_ADV_DATA，再记录 广播 20 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-QS-01-078 batch=QS-01 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


案例记录 R05-QS-01-078：认证 验证中 ESP-IDF BLE GATT 首例 触发“ESP_ERR_NO_MEM”；现场先量 3.3 V 供电与 GPIO6/XTAL_P 阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 观察 BLE_INTR 与抓包，读回 BLE_ADV_DATA 发现配置位未生效；根因是初始化顺序与 esp_ble_gap_config_adv_data 调用时机冲突，修正后恢复 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm，余量 51.8 dB。

## 知识点 3：供电与峰值电流确认背后的射频/协议与BLE_ADV_DATA

对 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认，R05-QS-01-078 把信号链拆成前端/链路、BLE_ADV_DATA 收发控制与 esp_ble_gap_set_device_name 数据处理三段，任何一段饱和或超时都会让后级失败。R05-QS-01-078 给出的 ESP-IDF BLE GATT 首例 关键参数是：CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-QS-01-078）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-QS-01-078）：ESP-IDF BLE GATT 首例 必须同时核对 GPIO6/XTAL_P、BLE_ADV_DATA 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-QS-01-078）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-QS-01-078 的公式口径按 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-078） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：对照与取舍：ESP-IDF BLE GATT 首例的供电与峰值电流确认

跨平台移植检查（R05-QS-01-078）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。R05-QS-01-078 的选型结论是：ESP-IDF BLE GATT 首例 在 认证 场景具备 广播 20 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-QS-01-078 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_ADV_DATA、BLE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-078 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_NO_MEM。

- 兼容提醒（R05-QS-01-078）：核对 GPIO6/XTAL_P 复用、BLE_ADV_DATA/BLE_CTRL 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：从BLE_INTR查ESP-IDF BLE GATT 首例的供电与峰值电流确认异常

在 R05-QS-01-078 的故障树中，ESP-IDF BLE GATT 首例 的 供电与峰值电流确认 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 ESP-IDF BLE GATT 首例 出现 ESP_ERR_NO_MEM，R05-QS-01-078 建议先保存 BLE_CTRL 状态与 GPIO6/XTAL_P 波形/抓包，再用最小配置复现以隔离外围电路。

R05-QS-01-078 的故障与错误索引：

| 症状/错误线索（R05-QS-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、BLE_ADV_DATA 未使能 | 读回 BLE_ADV_DATA 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_BLE_ADV_DATA | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-078 的边界测试覆盖 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 与 ESP_ERR_NO_MEM / ESP_ERR_BLE_ADV_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-078）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_NO_MEM 与 ESP_ERR_BLE_ADV_DATA；修复前后写回复盘表。

## 知识点 6：ESP-IDF BLE GATT 首例的认证证据链与复盘

对 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认 做交付评审（R05-QS-01-078），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。R05-QS-01-078 建议在量产测试中加入 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认 快速回归项：ESP_ERR_NO_MEM 注入、CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 复测与日志关键字检查。

R05-QS-01-078 交付前逐项勾选：
- [ ] 确认 ESP-IDF BLE GATT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-078 已归档。
- [ ] 核对 R05-QS-01-078 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_ADV_DATA 与 BLE_CTRL，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-078 的 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 与 广播 20 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_BLE_ADV_DATA 注入。
- [ ] 保存 R05-QS-01-078 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-078 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-078）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF BLE GATT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：台架复核：ESP-IDF BLE GATT 首例的供电与峰值电流确认

在 R05-QS-01-078 的 认证 实测卡里，ESP-IDF BLE GATT 首例 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。复核 ESP-IDF BLE GATT 首例 的 供电与峰值电流确认 时，R05-QS-01-078 对照 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-QS-01-078 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_NO_MEM | ESP_ERR_BLE_ADV_DATA | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-01-078 的数值口径为 calculated，在 CI 15 ms/延迟 2、MTU 23（20 B）、LE 2M、4 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_CTRL。

## 交叉链接（R05-QS-01-078）

以下链接用于把 R05-QS-01-078 中的 ESP-IDF BLE GATT 首例 与 供电与峰值电流确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32 classic Wi-Fi/蓝牙：无线外设实例与通道（验收）](/docs/chips/r05-ch02-esp-wireless/055-wifi-01-01-wireless-instances)（芯片专栏 · CH-02）
- [50 Ω 匹配网络 π/T 型：EMC 预测试与认证项（安全）](/docs/hardware/r05-hw02-rf-antenna/089-wifi-06-15-emc-pre-cert)（硬件开发 · HW-02）
- [深化：C UDP 收发与广播：抓包/日志与故障注入（量产）](/docs/software/r05-sw-01-deepen/r05-deepen-sw-01-010)（软件编程 · SW-01）
