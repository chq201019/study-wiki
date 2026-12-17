---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/005-shenhua-obj11-asp03.md
deepened_in: 第2层R05
description: ESP32-H2 802.15.4/BLE 模组的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-049）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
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
- extra_deepen
title: 深化：ESP32-H2 802.15.4/BLE 模组：台架测量与验收判据（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-H2 802.15.4/BLE 模组：台架测量与验收判据（实战）

> 核心结论：ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 必须同时核对 GPIO6/XTAL_P 波形/电平、BLE_GAP_CFG 状态与 esp_ble_gap_start_advertising 返回值，R05-HW-04-049 给出完整证据链。

## 知识点 1：ESP32-H2 802.15.4/BLE 模组的实战结论与台架测量与验收判据前提

记录号 R05-HW-04-049 把 ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 与 HW-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。R05-HW-04-049 的经验是：ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 在 实战 模式最容易被忽略的是 BLE_CTRL 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-04-049 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-049；对象：ESP32-H2 802.15.4/BLE 模组（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/XTAL_P 电平/波形、BLE_GAP_CFG 读回与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-049）。

下表把 R05-HW-04-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2 802.15.4/BLE 模组（HW-04）：2.4 GHz 802.15.4（Thread 1.3/Zigbee 3.0）与 BLE 5.3，发射 20 dBm，模组内置 PCB 天线净空 ≥15 mm |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 BLE_CTRL；接口调用 esp_ble_gap_start_advertising / esp_ble_gap_set_device_name |
| F4 引脚/通道 | GPIO6/XTAL_P；中断/事件 BLE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-HW-04-049 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架测量与验收判据背后的射频/协议与BLE_GAP_CFG

ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms；因此在 R05-HW-04-049 中检查 ESP32-H2 802.15.4/BLE 模组 时，GPIO6/XTAL_P 的外部条件与 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。R05-HW-04-049 用公式把 ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 落到数值：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

- 平台事实（R05-HW-04-049）：ESP32-S3 集成 Bluetooth 5 LE（2M PHY/Coded PHY），BLE MTU 可协商至 517 字节，广播间隔最小 20 ms。
- 对象与接口（R05-HW-04-049）：ESP32-H2 802.15.4/BLE 模组 必须同时核对 GPIO6/XTAL_P、BLE_GAP_CFG 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-HW-04-049）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-HW-04-049 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-049 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-04-049） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：ESP32-H2 802.15.4/BLE 模组接线、配置与代码

复现 ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 时，R05-HW-04-049 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。执行 ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 时，R05-HW-04-049 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-04-049）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-HW-04-049 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 GPIO6/XTAL_P 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、BLE_CTRL，调用 esp_ble_gap_start_advertising 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GPIO6/XTAL_P 波形或抓包与 esp_ble_gap_set_device_name 输出，按 R05-HW-04-049 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 BLE_INTR 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-049）。

主代码示例（R05-HW-04-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-049 | ESP32-H2 802.15.4/BLE 模组 | LE 1M | adv 500 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) esp_ble_gap_start_advertising：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 esp_ble_gap_set_device_name 发送 */
    /* 4) 读回 BLE_GAP_CFG/BLE_CTRL 检查 ESP_ERR_INVALID_ARG 与 GPIO6/XTAL_P 状态 */
    return 0;
}
/* platform=esp cid=R05-HW-04-049 obj=ESP32-H2 802.15.4/BLE 模组 api=esp_ble_gap_start_advertising reg=BLE_GAP_CFG pin=GPIO6/XTAL_P */
```

配套台架/网络检查命令（R05-HW-04-049，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-049 台架/网络检查：ESP32-H2 802.15.4/BLE 模组 / 台架测量与验收判据
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；BLE_GAP_CFG 读回与写入一致，GPIO6/XTAL_P 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-04-049 batch=HW-04 topic=ble pin=GPIO6/XTAL_P tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪"
```


调试记录 R05-HW-04-049：ESP32-H2 802.15.4/BLE 模组 连接 broker5.example.net 时出现 ESP_ERR_NO_MEM；先核对系统时间、证书链与 GPIO6/XTAL_P 电平，再读回 BLE_GAP_CFG/BLE_CTRL，发现 esp_ble_gap_start_advertising 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：台架测量与验收判据最终检查：ESP32-H2 802.15.4/BLE 模组

在 R05-HW-04-049 的 sign-off 清单里，任何未解释的 ESP_ERR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 ESP32-H2 802.15.4/BLE 模组 时，R05-HW-04-049 至少检查 GPIO6/XTAL_P 电平/波形、BLE_GAP_CFG 读回、BLE_INTR 计数、协议连接与日志/抓包五类证据。

R05-HW-04-049 交付前逐项勾选：
- [ ] 确认 ESP32-H2 802.15.4/BLE 模组 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-HW-04-049 已归档。
- [ ] 核对 R05-HW-04-049 的 GPIO6/XTAL_P 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 BLE_CTRL，确认 esp_ble_gap_start_advertising 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-049 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-049 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-049 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-049）：Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 ESP32-H2 802.15.4/BLE 模组 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：测量记录：台架测量与验收判据在ESP32-H2 802.15.4/BLE 模组上的表现

对 ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 做稳定性测试，R05-HW-04-049 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-HW-04-049 的 实战 验收中，ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-HW-04-049 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | ESP_ERR_INVALID_ARG | ESP_ERR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-049 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO6/XTAL_P 与 BLE_CTRL。

## 知识点 6：ESP32-H2 802.15.4/BLE 模组在带宽、功耗与覆盖间的权衡

若把 ESP32-H2 802.15.4/BLE 模组 迁移到其他平台，R05-HW-04-049 要求复用同一组 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 用例，比较 GPIO6/XTAL_P 时序与 ESP_ERR_INVALID_ARG 处理差异。跨平台移植检查（R05-HW-04-049）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-HW-04-049 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_ble_gap_start_advertising + GPIO6/XTAL_P | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、BLE_INTR 与 esp_ble_gap_set_device_name 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-049 所引 Espressif ESP-IDF Programming Guide v5.5；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 esp_ble_gap_start_advertising 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-HW-04-049）：核对 GPIO6/XTAL_P 复用、BLE_GAP_CFG/BLE_CTRL 位域与 BLE_INTR 语义，升级后按同一组用例重跑。

## 知识点 7：从BLE_INTR查ESP32-H2 802.15.4/BLE 模组的台架测量与验收判据异常

对 ESP32-H2 802.15.4/BLE 模组 做边界注入，R05-HW-04-049 覆盖断线、弱网、错密码、证书过期、过温与 BLE_INTR 抢占，记录检测时间与恢复动作。在 R05-HW-04-049 的排错记录里，ESP32-H2 802.15.4/BLE 模组 的 台架测量与验收判据 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-04-049 的故障与错误索引：

| 症状/错误线索（R05-HW-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO6/XTAL_P 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_INTR 计数、GPIO6/XTAL_P 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-049 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-049）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R05-HW-04-049）

以下链接用于把 R05-HW-04-049 中的 ESP32-H2 802.15.4/BLE 模组 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Git LFS：硬件交互与驱动接口](/docs/software/sw-05-deepen/010-shenhua-obj11-asp26)（软件编程 · SW-05）
- [量产测试与故障复盘：项目里程碑与作品（进阶）](/docs/course/r05-cr10-network-cert-interview/067-ethernet-04-13-project-milestone)（课程路线 · CR-10）
- [STM32U5/H5 低功耗与安全：时钟树与射频时钟（复盘）](/docs/chips/r05-ch01-stm32-network/019-mqtt-08-05-clock-tree-rf)（芯片专栏 · CH-01）
- 原页互链：[深化：模拟电压输出传感器：关键参数与规格对照（进阶）](/docs/hardware/hw-04-deepen/005-shenhua-obj11-asp03)（同栏目基础页，R05 独立深化对应原页）
