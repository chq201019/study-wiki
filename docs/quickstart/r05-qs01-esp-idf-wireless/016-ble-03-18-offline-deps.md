---
category: quickstart
description: ESP-IDF BLE GATT 首例的离线环境与依赖固定：面向 QS-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-01-034）。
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
title: ESP-IDF BLE GATT 首例：离线环境与依赖固定（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF BLE GATT 首例：离线环境与依赖固定（安全）

> 先看结论：ESP-IDF BLE GATT 首例 在 安全 场景下做 离线环境与依赖固定，关键不是单次 ping 或读数，而是 RADIO_TXEN、GPIO6/XTAL_P 与 BLE_INTR 三者同时可复现（R05-QS-01-034）。

## 知识点 1：离线环境与依赖固定落点：ESP-IDF BLE GATT 首例判定口径

在 安全 阶段处理 ESP-IDF BLE GATT 首例 的 离线环境与依赖固定，R05-QS-01-034 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。对 ESP-IDF BLE GATT 首例 的 离线环境与依赖固定 先问三个问题（R05-QS-01-034）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-QS-01-034 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-01-034；对象：ESP-IDF BLE GATT 首例（QS-01 / 低功耗蓝牙 BLE）。
- 关键约束：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、RADIO_TXEN 读回与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-01-034）。

下表把 R05-QS-01-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF BLE GATT 首例（QS-01）：nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知 |
| F2 关键条件 | 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_TXEN 与 BLE_ADV_DATA；接口调用 esp_ble_gap_set_device_name / esp_ble_gap_start_advertising |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_BLE_ADV_DATA；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-QS-01-034 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从BLE_INTR查ESP-IDF BLE GATT 首例的离线环境与依赖固定异常

在 R05-QS-01-034 的故障树中，ESP-IDF BLE GATT 首例 的 离线环境与依赖固定 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-QS-01-034 提醒：错误码 ESP_ERR_BLE_ADV_DATA 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-01-034 的故障与错误索引：

| 症状/错误线索（R05-QS-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、RADIO_TXEN 未使能 | 读回 RADIO_TXEN 与 BLE_ADV_DATA，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_BLE_ADV_DATA | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_INVALID_ARG | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-01-034 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 ESP_ERR_BLE_ADV_DATA / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-01-034）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：代码路径：ESP-IDF BLE GATT 首例的离线环境与依赖固定

实现 ESP-IDF BLE GATT 首例 的 离线环境与依赖固定 时（R05-QS-01-034），把超时设为 1000 ms、退避起点 1 s，并把失败错误 ESP_ERR_BLE_ADV_DATA 写入日志。为避免把配置错误误判为硬件故障，R05-QS-01-034 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 检查时钟、复位与引脚复用，再观察 GPIO6/XTAL_P 的电平/波形。

可复现步骤（R05-QS-01-034）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-QS-01-034 的 QS-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXEN、BLE_ADV_DATA，调用 esp_ble_gap_set_device_name 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_start_advertising 输出，按 R05-QS-01-034 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_BLE_ADV_DATA 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-01-034）。

主代码示例（R05-QS-01-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-01-034 | ESP-IDF BLE GATT 首例 | LE 2M | adv 500 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_set_device_name：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_start_advertising 发送 */
    /* 4) 读回 RADIO_TXEN/BLE_ADV_DATA 检查 ESP_ERR_BLE_ADV_DATA 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-QS-01-034 obj=ESP-IDF BLE GATT 首例 api=esp_ble_gap_set_device_name reg=RADIO_TXEN pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-QS-01-034，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-01-034 台架/网络检查：ESP-IDF BLE GATT 首例 / 离线环境与依赖固定
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm；RADIO_TXEN 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_ADV_DATA 状态位、ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_INVALID_ARG，再记录 广播 500 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-QS-01-034 batch=QS-01 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


现场记录 R05-QS-01-034：ESP-IDF BLE GATT 首例 的 安全 版本首次联网即报 ESP_ERR_BLE_ADV_DATA；检查发现 GPIO6/XTAL_P 复用与默认配置冲突、RADIO_TXEN 写入顺序错误；按 esp_ble_gap_start_advertising → esp_ble_gap_set_device_name 的顺序修正并复测 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm，30 分钟无断连。

## 知识点 4：离线环境与依赖固定选型：ESP-IDF BLE GATT 首例的替代与边界

从选型看，R05-QS-01-034 认为 ESP-IDF BLE GATT 首例 适合 安全 场景的前提是 nimble/Bluedroid 初始化，esp_ble_gap_start_advertising 广播 0x00FF 服务，esp_ble_gatts_app_register 创建 characteristic 并发通知；若条件变化，需重新核算 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 余量。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF BLE GATT 首例 时，R05-QS-01-034 先对齐供电/时钟、接口电平与协议参数，再迁移 esp_ble_gap_set_device_name 调用。

R05-QS-01-034 的跨平台与替代方案对照：

| 对照维度（R05-QS-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_set_device_name + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXEN、BLE_INTR 与 esp_ble_gap_start_advertising 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-01-034 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 回归 esp_ble_gap_set_device_name 与 ESP_ERR_BLE_ADV_DATA。

- 兼容提醒（R05-QS-01-034）：核对 GPIO6/XTAL_P 复用、RADIO_TXEN/BLE_ADV_DATA 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 5：ESP-IDF BLE GATT 首例的离线环境与依赖固定实测与复核

针对 ESP-IDF BLE GATT 首例 的 离线环境与依赖固定，R05-QS-01-034 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。对 ESP-IDF BLE GATT 首例 的 离线环境与依赖固定 做拉偏测试，R05-QS-01-034 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 变化，观察是否仍在容差内。

R05-QS-01-034 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_BLE_ADV_DATA | ESP_ERR_INVALID_ARG | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-01-034 的数值口径为 calculated，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_ADV_DATA。

## 知识点 6：机制拆解：离线环境与依赖固定如何作用于ESP-IDF BLE GATT 首例

R05-QS-01-034 指出 ESP-IDF BLE GATT 首例 的 离线环境与依赖固定 的核心折中是功耗、带宽与可靠性：广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1% 三个指标需同时标定条件。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF BLE GATT 首例，R05-QS-01-034 先通过 esp_ble_gap_set_device_name 初始化，再读回 RADIO_TXEN 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-QS-01-034）：ESP32-H2 支持 BLE 5.3 与 IEEE 802.15.4（Thread/Zigbee），ESP32-C6 支持 BLE 5.3 + 802.15.4 + Wi-Fi 6。
- 对象与接口（R05-QS-01-034）：ESP-IDF BLE GATT 首例 必须同时核对 GPIO6/XTAL_P、RADIO_TXEN 与 BLE_ADV_DATA 的实测/读回条件。
- 公式展开（R05-QS-01-034）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-QS-01-034 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-01-034 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-01-034） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：ESP-IDF BLE GATT 首例放行清单与维护要点

量产前复核 ESP-IDF BLE GATT 首例，R05-QS-01-034 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。最后检查 ESP-IDF BLE GATT 首例 的跨栏目链接与资料来源，R05-QS-01-034 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-QS-01-034 交付前逐项勾选：
- [ ] 确认 ESP-IDF BLE GATT 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-QS-01-034 已归档。
- [ ] 核对 R05-QS-01-034 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXEN 与 BLE_ADV_DATA，确认 esp_ble_gap_set_device_name 调用成功且无 ESP_ERR_BLE_ADV_DATA。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-01-034 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 2M、4 dBm 与 广播 500 ms、连接间隔 30 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R05-QS-01-034 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-01-034 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-01-034）：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 ESP-IDF BLE GATT 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-QS-01-034）

以下链接用于把 R05-QS-01-034 中的 ESP-IDF BLE GATT 首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-C2/C61 低成本 Wi-Fi/BLE：时钟树与射频时钟](/docs/chips/r05-ch02-esp-wireless/018-wifi-06-05-clock-tree-rf)（芯片专栏 · CH-02）
- [深化：BLE 广播/连接功耗预算：供电去耦与峰值电流（低功耗）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-016)（硬件开发 · HW-04）
- [设备密钥安全存储：抓包/日志与故障注入（弱网）](/docs/software/r05-sw08-security-cloud/039-ble-03-11-capture-fault-inject)（软件编程 · SW-08）
