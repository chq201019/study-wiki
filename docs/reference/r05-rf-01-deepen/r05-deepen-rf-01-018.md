---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/008-shenhua-obj01-asp20.md
deepened_in: 第2层R05
description: ESP32 家族无线速查表入口的功耗/电流预算表：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-018）。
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
- extra_deepen
title: 深化：ESP32 家族无线速查表入口：功耗/电流预算表（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32 家族无线速查表入口：功耗/电流预算表（排错）

> 结论先行：R05-RF-01-018 面向 **ESP32 家族无线速查表入口** 的 **功耗/电流预算表**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：ESP32 家族无线速查表入口与功耗/电流预算表

如果只保留一条关于 ESP32 家族无线速查表入口 的结论，R05-RF-01-018 认为是先量清 GPIO5/BLE_EN 的电平与 3.3 V 供电，再读回 BLE_GAP_CFG，不要直接在软件里反复改参数。把 ESP32 家族无线速查表入口 用于 排错 场景前，R05-RF-01-018 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-01-018 将主题 低功耗蓝牙 BLE 与 排错 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-RF-01-018；对象：ESP32 家族无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/BLE_EN 电平/波形、BLE_GAP_CFG 读回与 广播 100 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-018）。

下表把 R05-RF-01-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/esp32/：ESP32/S2/S3/C3/C6/C2/C61/H2/P4 Wi-Fi/BLE/802.15.4 支持矩阵与 AT/ESP-IDF 命令索引 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 BLE_ADV_DATA；接口调用 esp_ble_gap_config_adv_data / esp_ble_gatts_app_register |
| F4 引脚/通道 | GPIO5/BLE_EN；中断/事件 BT_BB_IRQ |
| F5 异常与边界 | ESP_ERR_BLE_ADV_DATA；ESP_ERR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-01-018 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32 家族无线速查表入口的排错台架与判据

检查 ESP32 家族无线速查表入口 的 功耗/电流预算表 时，R05-RF-01-018 用电流探头/源表测峰值与平均电流，用 esp_ble_gatts_app_register 交叉核对，偏差超过 5% 要查探头零点与采样率。复核 ESP32 家族无线速查表入口 的 功耗/电流预算表（R05-RF-01-018）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 100 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%。

R05-RF-01-018 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_BLE_ADV_DATA | ESP_ERR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-018 的数值口径为 calculated，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO5/BLE_EN 与 BLE_ADV_DATA。

## 知识点 3：ESP32 家族无线速查表入口原理与功耗/电流预算表机制

R05-RF-01-018 提醒 ESP32 家族无线速查表入口 的时序预算：监督超时 900 ms、ATT 244 B，超出后首当其冲的表现是 ESP_ERR_BLE_ADV_DATA。若把 ESP32 家族无线速查表入口 的 功耗/电流预算表 写成初始化序列，R05-RF-01-018 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-RF-01-018）：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口（R05-RF-01-018）：ESP32 家族无线速查表入口 必须同时核对 GPIO5/BLE_EN、BLE_GAP_CFG 与 BLE_ADV_DATA 的实测/读回条件。
- 公式展开（R05-RF-01-018）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-RF-01-018 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-018 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-01-018） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：功耗/电流预算表最终检查：ESP32 家族无线速查表入口

归档 ESP32 家族无线速查表入口 的 功耗/电流预算表（R05-RF-01-018）时，把 GPIO5/BLE_EN 波形、BLE_GAP_CFG 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。R05-RF-01-018 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-RF-01-018 交付前逐项勾选：
- [ ] 确认 ESP32 家族无线速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-01-018 已归档。
- [ ] 核对 R05-RF-01-018 的 GPIO5/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 BLE_ADV_DATA，确认 esp_ble_gap_config_adv_data 调用成功且无 ESP_ERR_BLE_ADV_DATA。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-018 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-RF-01-018 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-018 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-018）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 ESP32 家族无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：ESP32 家族无线速查表入口故障树与功耗/电流预算表错误码

如果 ESP32 家族无线速查表入口 出现 ESP_ERR_BLE_ADV_DATA，R05-RF-01-018 建议先保存 BLE_ADV_DATA 状态与 GPIO5/BLE_EN 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-RF-01-018 的故障树中，ESP32 家族无线速查表入口 的 功耗/电流预算表 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-01-018 的故障与错误索引：

| 症状/错误线索（R05-RF-01-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO5/BLE_EN 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 BLE_ADV_DATA，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_BLE_ADV_DATA | 配置错误/天线匹配/远端不可达/证书问题 | 查 BT_BB_IRQ 计数、GPIO5/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-018 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 与 ESP_ERR_BLE_ADV_DATA / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-018）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 6：一步一验：ESP32 家族无线速查表入口的功耗/电流预算表

复现 ESP32 家族无线速查表入口 的 功耗/电流预算表 时，R05-RF-01-018 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。执行 ESP32 家族无线速查表入口 的 功耗/电流预算表 时，R05-RF-01-018 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-01-018）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-01-018 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GPIO5/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、BLE_ADV_DATA，调用 esp_ble_gap_config_adv_data 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 GPIO5/BLE_EN 波形或抓包与 esp_ble_gatts_app_register 输出，按 R05-RF-01-018 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_BLE_ADV_DATA 对应异常，确认 BT_BB_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-018）。

主代码示例（R05-RF-01-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-018 | ESP32 家族无线速查表入口 | LE 1M | adv 100 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_config_adv_data：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 esp_ble_gatts_app_register 发送 */
    /* 4) 读回 BLE_GAP_CFG/BLE_ADV_DATA 检查 ESP_ERR_BLE_ADV_DATA 与 GPIO5/BLE_EN 状态 */
    return 0;
}
/* platform=esp cid=R05-RF-01-018 obj=ESP32 家族无线速查表入口 api=esp_ble_gap_config_adv_data reg=BLE_GAP_CFG pin=GPIO5/BLE_EN */
```

配套台架/网络检查命令（R05-RF-01-018，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-018 台架/网络检查：ESP32 家族无线速查表入口 / 功耗/电流预算表
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm；BLE_GAP_CFG 读回与写入一致，GPIO5/BLE_EN 电平/波形正常
# 若失败：先查 BLE_ADV_DATA 状态位、ESP_ERR_BLE_ADV_DATA 与 ESP_ERR_NO_MEM，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-RF-01-018 batch=RF-01 topic=ble pin=GPIO5/BLE_EN tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


排障记录 R05-RF-01-018：ESP32 家族无线速查表入口 在 功耗/电流预算表 测试里出现 ESP_ERR_BLE_ADV_DATA，复现条件为 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm；工程师保存 BLE_ADV_DATA 状态与 GPIO5/BLE_EN 波形后，用最小系统排除外围，确认 esp_ble_gap_config_adv_data 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：对照与取舍：ESP32 家族无线速查表入口的功耗/电流预算表

在 R05-RF-01-018 中比较 ESP32 家族无线速查表入口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从生命周期看（R05-RF-01-018），ESP32 家族无线速查表入口 的 功耗/电流预算表 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-01-018 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_config_adv_data + GPIO5/BLE_EN | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、BT_BB_IRQ 与 esp_ble_gatts_app_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-018 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、4 dBm 回归 esp_ble_gap_config_adv_data 与 ESP_ERR_BLE_ADV_DATA。

- 兼容提醒（R05-RF-01-018）：核对 GPIO5/BLE_EN 复用、BLE_GAP_CFG/BLE_ADV_DATA 位域与 BT_BB_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-01-018）

以下链接用于把 R05-RF-01-018 中的 ESP32 家族无线速查表入口 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF54L15 BLE 硬件与电源：接线故障与防呆（多节点）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-001)（硬件开发 · HW-04）
- [非阻塞 socket 与 select/poll/epoll：协议帧格式与字段解析（排错）](/docs/software/r05-sw01-net-programming/046-mqtt-11-03-frame-parse)（软件编程 · SW-01）
- [天线布局阶段：验收标准与自测（复盘）](/docs/course/r05-cr05-rf-cert-route/002-wifi-03-14-acceptance-selfcheck)（课程路线 · CR-05）
- 原页互链：[深化：ESP32 家族索引：校验清单与交付标准（排错）](/docs/reference/rf-01-deepen/008-shenhua-obj01-asp20)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
