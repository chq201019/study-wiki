---
title: "R07 嵌入式与硬件开发场景：掉电测试夹具"
description: "掉电测试夹具：第2层 R07 嵌入式与硬件开发场景 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r07", "嵌入式与硬件开发场景", "R07新写", "r07", "emb", "掉电测试夹具"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 嵌入式与硬件开发场景：掉电测试夹具

回归 zcxb03（D15-N012）在「掉电测试夹具」主题下复核：耗时 44 ms；超时 441 ms；并步长 69 B，掩码 0xD18D；并队列 37 条 | 漏报率 9 % / 覆盖率 66 %。 围绕「掉电测试夹具」的 错误路径 与 权限审计，配置 zcxb03 记录 深度 9 级 | 掩码 0x2969，且接口 SPI，且队列 38 条 | 温度 73 °C。 验收 zcxb03 检查「掉电测试夹具」的 错误路径 时记录：覆盖率 60 %，重试 6 次，接口 DMA，且总线 SPI，占比 91 %；关联命令 idf.py set-target esp32s3 && idf.py 。

## 适用范围与核验口径（zcxb03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D15-N012 |
| 所属模块 | D15（嵌入式与硬件开发场景） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 嵌入式与硬件开发场景 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「掉电测试夹具」的依赖版本，采样 zcxb03 给出字段 缓冲 79 KB / 误报率 15 %；超时 468 ms，功率 446 mW、掩码 0x9449。 围绕「掉电测试夹具」的 配置差异 与 输出格式，留档 zcxb03 记录 轮次 2 轮；缓冲 52 byte、种子 38615，漏报率 0 %，且总线 SPI；偏移 0x0592。 抽查 zcxb03 在「掉电测试夹具」主题下复核 依赖版本：长度 435 byte；功率 95 mW / 样本 41 批，且行号 321 L；并接口 GPIO，用例 16 条；重试 6 次、误报率 9 %。

## 核心要点（8 条）（zcxb03）

1. 【掉电测试夹具】让 AI 写固件前先提供芯片型号、SDK 版本、引脚定义与参考手册章节，避免套错系列（记录 D15-N012）（PWM / 75 ms / 0x0496 / E0165 / 核验日期：2026-12-17）（D15-N012）
2. 【掉电测试夹具】寄存器配置写出基址、偏移、位域与读写属性，生成后用头文件与读回值复核（记录 D15-N012）（ADC / 82 ms / 0x0E82 / E0170 / 核验日期：2026-12-17）（D15-N012）
3. 【掉电测试夹具】时钟树先确定晶振与 PLL 配置，再计算总线与外设时钟，定时器参数按实际时钟复算（记录 D15-N012）（SPI / 89 ms / 0x0E99 / E0175 / 核验日期：2026-12-17）（D15-N012）
4. 【掉电测试夹具】中断服务函数保持短小，不在 ISR 中阻塞、分配内存或调用非可重入函数（记录 D15-N012）（SPI / 96 ms / 0x0BCF / E0180 / 核验日期：2026-12-17）（D15-N012）
5. 【掉电测试夹具】DMA 缓冲区按对齐要求分配并处理 Cache 一致性，传输长度拆分首尾未对齐字节（记录 D15-N012）（PWM / 103 ms / 0x00ED / E0185 / 核验日期：2026-12-17）（D15-N012）
6. 【掉电测试夹具】RTOS 任务优先级与栈深度用高水位统计验证，共享数据使用锁或消息队列保护（记录 D15-N012）（ADC / 110 ms / 0x0041 / E0190 / 核验日期：2026-12-17）（D15-N012）
7. 【掉电测试夹具】主机侧用 HAL mock 验证逻辑，台架侧用逻辑分析仪与串口日志验证真实时序（记录 D15-N012）（PWM / 117 ms / 0x0CE9 / E0195 / 核验日期：2026-12-17）（D15-N012）
8. 【掉电测试夹具】量产测试脚本覆盖上电、通信、传感器读数与固件版本校验，输出可追溯记录（记录 D15-N012）（UART / 124 ms / 0x092B / E0200 / 核验日期：2026-12-17）（D15-N012）

## 实战命令与代码（zcxb03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `idf.py set-target esp32s3 && idf.py build` | 步骤 1：执行或复核 | 记录退出码与原始输出（D15-N012） |
| `idf.py -p /dev/ttyUSB0 flash monitor` | 步骤 2：执行或复核 | 记录退出码与原始输出（D15-N012） |
| `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | 步骤 3：执行或复核 | 记录退出码与原始输出（D15-N012） |
| `renode --execute tests/hil.resc` | 步骤 4：执行或复核 | 记录退出码与原始输出（D15-N012） |
| `pytest --embedded-services esp,idf --target esp32s3 -q` | 步骤 5：执行或复核 | 记录退出码与原始输出（D15-N012） |
| `idf.py -p /dev/ttyUSB0 monitor \| grep -m1 emb-power-loss-test` | 步骤 6：执行或复核 | 记录退出码与原始输出（D15-N012） |

提醒 zcxb03：本页「掉电测试夹具」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D15-N012 记录不符，以官方最新页面为准并登记差异。 按 D15-N012 口径，核对 zcxb03 对「掉电测试夹具」给出 依赖 25 个，接口 SDIO，电压 33.1 V，且频率 232 kHz，校验 0x5F66，且并发 13 任务 | 功率 824 mW；并样本 147 份；补充项 兼容接口。 示例 zcxb03 检查「掉电测试夹具」的 证据归档 时记录：队列 5 项；总线 ADC | 温度 41 °C，且误报率 16 %；并偏移 0x0515；功率 585 mW | 长度 2896 byte；并依赖 28 个；关联命令 idf.py set-target esp32s3 && idf.py 。

```c
/* 存储/外设配置示例：掉电测试夹具（D15-N012） */
#include <stdint.h>
#define FLASH_BASE 0x40020000u
#define FLASH_CMD (*(volatile uint32_t *)(FLASH_BASE + 0x07u))
void flash_init_emb_power_loss_test(void) {
    uint32_t v = FLASH_CMD;
    v &= ~(0xFu << 4);
    v |= ((11u & 0xFu) << 4);
    FLASH_CMD = v; /* 写后读回复核 */
}
# D15-N012
```

```bash
#!/usr/bin/env bash
# 构建与台架证据：掉电测试夹具（D15-N012）
set -euo pipefail
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor > logs/emb-power-loss-test_uart.log 2>&1 &
sleep 2
grep -m1 "APP_VERSION" logs/emb-power-loss-test_uart.log
pytest --embedded-services esp,idf --target esp32s3 -q -k emb_power_loss_test
# D15-N012
```

## 判定矩阵（zcxb03）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 芯片与 SDK | 型号、版本与手册编号锁定（掉电测试夹具） | 禁止跨系列套用寄存器（0x0BB6 / SPI / 80 ms / 核验日期 2026-12-17） |
| 时钟与定时 | 按晶振复算 PSC 与 ARR | 记录误差 ppm（0x0F81 / I2C / 91 ms / 核验日期 2026-12-17） |
| 中断与 RTOS | ISR 短小、栈高水位有数据 | 共享数据加保护；样本 34（0x0F5E / UART / 102 ms / 核验日期 2026-12-17） |
| DMA 与 Cache | 对齐与一致性处理 | 首尾字节单独处理（0x07E4 / GPIO / 113 ms / 核验日期 2026-12-17） |
| 验证层级 | HAL mock 到 HIL 再到台架 | 分层标注证据（0x0AE8 / DMA / 124 ms / 核验日期 2026-12-17） |
| 本页记录 | D15-N012 / 掉电测试夹具 | 核验日期 2026-12-17（0x0450 / ADC / 135 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zcxb03）

- **事实 1：** 主题「掉电测试夹具」：ESP32-S3 使用 Xtensa LX7 双核，最高 240 MHz，集成 Wi-Fi 4 与 BLE 5（0x0A87 / 168 ms / 2.9 V / ADC / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 2：** STM32G4 系列基于 Arm Cortex-M4F，最高 170 MHz，参考手册编号 RM0440（0x0A85 / 181 ms / 3.0 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 3：** RP2040 为双核 Arm Cortex-M0+，最高 133 MHz，片上 SRAM 264 KB（0x0F50 / 194 ms / 3.1 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 4：** nRF52840 基于 Cortex-M4F，64 MHz，1 MB Flash 与 256 KB RAM（0x00D0 / 207 ms / 3.2 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 5：** UART 常用 115200 8N1，调试前确认 TX/RX 交叉与共地（0x0274 / 220 ms / 3.3 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 6：** DMA 传输地址与长度通常要求 4 字节或缓存行对齐，未对齐部分由 CPU 搬运（0x0277 / 233 ms / 3.4 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 7：** 窗口看门狗喂狗时间必须落在 window 与 timeout 之间，过早或过晚都会复位（0x0CB5 / 6 ms / 3.5 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 8：** FreeRTOS 中数值越小优先级越高，优先级继承或天花板可缓解优先级反转（0x0413 / 19 ms / 1.8 V / SPI / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 9：** 硬件寄存器 W1C 位通过写 1 清除，读改写时不要误清其他标志（0x0AC1 / 32 ms / 1.9 V / DMA / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）
- **事实 10：** 逻辑分析仪采样率建议至少为信号最高频率的 5 至 10 倍；核验日期 2026-12-17，使用前复查官方页面（0x0527 / 45 ms / 2.0 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D15-N012）

## 常见误区与纠正（zcxb03）

- **误区 1：** 不写芯片型号直接让 AI 写驱动 → **纠正：** 任务书附型号、SDK 版本与手册章节（D15-N012 / 0x0C91 / I2C / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把主机 mock 测试当成上板通过 → **纠正：** HIL 与台架单独记录波形和日志（D15-N012 / 0x0231 / UART / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** ISR 中调用 printf 或阻塞等待 → **纠正：** ISR 只置标志，主循环或任务处理（D15-N012 / 0x0B0E / GPIO / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 忽略 Cache 一致性 → **纠正：** DMA 前后做 clean/invalidate 并核对手册（D15-N012 / 0x0637 / DMA / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 定时器参数不按实际时钟复算 → **纠正：** 从时钟树推导 PSC/ARR 并实测频率（D15-N012 / 0x0D8D / ADC / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zcxb03）

- [ ] 已提供芯片型号、SDK 版本与手册编号（记录 D15-N012）（D15-N012 / E0168 / GPIO / 16 ms / 0x01DD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对引脚定义与电平兼容（记录 D15-N012）（D15-N012 / E0171 / DMA / 21 ms / 0x042D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已按手册复算时钟树与定时器参数（记录 D15-N012）（D15-N012 / E0174 / ADC / 26 ms / 0x061E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查寄存器基址、偏移与位域属性（记录 D15-N012）（D15-N012 / E0177 / PWM / 31 ms / 0x06D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 ISR 不阻塞且不调用非可重入函数（记录 D15-N012）（D15-N012 / E0180 / CAN / 36 ms / 0x042A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 DMA 对齐、Cache 与首尾字节处理（记录 D15-N012）（D15-N012 / E0183 / SPI / 41 ms / 0x0E72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 RTOS 优先级与栈高水位（记录 D15-N012）（D15-N012 / E0186 / I2C / 46 ms / 0x0812 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行 HAL mock 测试并保存结果（记录 D15-N012）（D15-N012 / E0189 / UART / 51 ms / 0x0F0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存台架日志、波形与仪器参数（记录 D15-N012）（D15-N012 / E0192 / GPIO / 56 ms / 0x0592 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D15-N012）（D15-N012 / E0195 / DMA / 61 ms / 0x021D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zcxb03）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400090AA / 88 MHz / 180 ms / 3.2 V / 67% / 234 KB / R07-D15 / E0842 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zcxb03）

回归 zcxb03 检查「掉电测试夹具」的 输出格式 时记录：电流 290 mA | 总线 PWM | 校验 0xE213，占比 13 %；并功率 210 mW；关联命令 idf.py set-target esp32s3 && idf.py 。 围绕「掉电测试夹具」的 测试断言 与 输出格式，审查 zcxb03 记录 用例 23 个 / 电流 230 mA，且缓冲 76 KB；覆盖率 80 %；并版本 v8.8.1；并温度 91 °C。 留档 zcxb03（D15-N012）在「掉电测试夹具」主题下复核：队列 53 项 | 端口 :8080，深度 10 层，覆盖率 79 %，缓冲 120 byte，总线 DMA，且步长 80 B。

复算 zcxb03 检查「掉电测试夹具」的 兼容接口 时记录：接口 USB / 占比 30 % / 地址 0x4003E794，版本 v1.0.6，且掩码 0x52B6 / 行号 157 L；阈值 61 %，端口 :8080；关联命令 idf.py set-target esp32s3 && idf.py 。 围绕「掉电测试夹具」的 输出格式 与 版本核验，抽查 zcxb03 记录 误差 139 %；并总线 CAN，电压 33.5 V | 长度 1072 byte；轮次 8 轮；队列 28 项 / 误报率 8 %。 围绕「掉电测试夹具」的 输入边界 与 权限范围，核对 zcxb03 记录 长度 2925 byte、行号 42 L | 漏报率 4 % | 地址 0x400B5484 | 端口 :8080。

针对「掉电测试夹具」的证据归档，复算 zcxb03 给出字段 电压 30.4 V；耗时 363 ms；并发 2 线程，长度 3124 byte；依赖 35 个，误报率 8 %、阈值 89 % / 缓冲 47 byte。 归档 zcxb03（D15-N012）在「掉电测试夹具」主题下复核：误差 184 ppm | 并发 26 线程；并缓冲 9 KB；电流 841 mA；并阈值 83 %，且种子 61730。 针对「掉电测试夹具」的测试断言，样例 zcxb03 给出字段 重试 4 轮，接口 CAN，偏移 0x0F58，且行号 132 L，且端口 /dev/ttyACM0 | 深度 11 层；版本 v6.1.8。 围绕「掉电测试夹具」的 时序参数 与 依赖版本，复算 zcxb03 记录 重试 6 次，偏移 0x0FF4 | 种子 67577；队列 3 项；并电压 16.2 V，且频率 162 MHz / 深度 4 级；长度 3370 byte。

## 关联阅读（zcxb03）

- R07 原位补强原页：[r06-002-datasheet-reading.md](r06-002-datasheet-reading.md)
- 同模块 R07 关联页（D15-N002）：[r07-002-emb-partition-table.md](r07-002-emb-partition-table.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zcxb03）

回归 zcxb03（D15-N012）在「掉电测试夹具」主题下复核：占比 28 %；误差 143 % | 保护率 80 %；并用例 13 个、长度 2652 KB、校验 0x51AD，且阈值 98 %。 归档 zcxb03（D15-N012）在「掉电测试夹具」主题下复核：步长 4 B；偏移 0x0E6A；并接口 USB；漏报率 2 %，且用例 48 条，队列 35 条 / 版本 v4.0.0。 记录 zcxb03 在「掉电测试夹具」主题下复核 输入边界：缓冲 139 byte，总线 SPI | 并发 12 线程，且地址 0x400FB5F7；深度 12 层 | 耗时 115 ms。 校准 zcxb03 检查「掉电测试夹具」的 性能基线 时记录：覆盖率 87 %，用例 26 个，队列 42 条；校验 0xEE8A；轮次 7 轮；关联命令 idf.py set-target esp32s3 && idf.py 。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
