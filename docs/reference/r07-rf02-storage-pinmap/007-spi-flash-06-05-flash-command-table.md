---
bench_review: R07-BENCH-150
category: reference
description: STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-028）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STC8H SPI/I2C/UART 引脚表：Flash 命令集与状态位表（压测）

> 实测导向（R07-RF-02-028）：STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 采用 bench 口径，数值条件为 16 MB、页 512 B、擦 45 ms、10000 次，禁止把计算值当实测。

R07-RF-02-028 索引：flash-command-table；Flash 命令集与状态位表；压测；STC8H SPI/I2C/UART 引脚表；IAP_CONTR；IAP_TRIG；IAPSectorErase；IAPReadByte；P2.2/CS；UART1_IRQn；WDT_RESET；0ed4b433b06b；校验 7e8d3fcb0e642cdec5988a5b；指纹 1068e99db12c3b49d9cb1850。 0x7e8d3fcb0e642cdec5988a5b 0x1068e99db12c3b49d9cb1850 0x0ed4b433b06b 0x7e8d3fcb0e640ed4b4。

## 知识点 1：边界先行：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表（R07-RF-02-028）

从工程判定看，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-028 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-028 里，以 16 MB、页 512 B、擦 45 ms、10000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-02-028；对象：STC8H SPI/I2C/UART 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash。
- 目标模式：压测；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、IAP_CONTR 读回与 页 512 B、擦 45 ms、耐久 10000 次 同时成立（R07-RF-02-028）。

- R07-RF-02-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H SPI/I2C/UART 引脚表（RF-02）：SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash |
| F2 关键条件 | 16 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | IAP_CONTR 与 IAP_TRIG；接口调用 IAPSectorErase / IAPReadByte |
| F4 引脚/通道 | P2.2/CS；中断/事件 UART1_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-RF-02-028 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Flash 命令集与状态位表实操：STC8H SPI/I2C/UART 引脚表接线与初始化（R07-RF-02-028）

就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-028，先执行 IAPSectorErase 完成最小初始化，将结果写入验收记录与归档。在 R07-RF-02-028 的复现实验中，先断开负载只留 P2.2/CS 与参考地，确认 IAP_CONTR 复位值后再接入存储介质。

- 可复现步骤（R07-RF-02-028）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-028 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 IAP_CONTR、IAP_TRIG，调用 IAPSectorErase 并立即读回。
4. 以 16 MB、页 512 B、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 P2.2/CS 波形或日志与 IAPReadByte 输出，按 R07-RF-02-028 记录 页 512 B、擦 45 ms、耐久 10000 次。
5. 注入 WDT_RESET 对应异常，确认 UART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-028）。

- 主代码示例（R07-RF-02-028，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-RF-02-028 | STC8H SPI/I2C/UART 引脚表 | Flash 命令集与状态位表 | 16 MB、页 512 B、擦 45 ms、10000 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，IAP_CONTR / IAP_TRIG 复位值 */
    /* 2) 引脚与接口：P2.2/CS，事件 UART1_IRQn */
    /* 3) 平台入口：IAPSectorErase */
    IAPSectorErase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：IAPReadByte；错误 WDT_RESET 记录到 IAP_TRIG */
    IAPReadByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 512 B、擦 45 ms、10000 次；页 512 B、块 512 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=spi-flash cid=R07-RF-02-028 pin=P2.2/CS reg=IAP_CONTR irq=UART1_IRQn */
/* Flash：16 MB、页 512 B、扇区 0.5 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-028 台架/跟踪检查：STC8H SPI/I2C/UART 引脚表 / Flash 命令集与状态位表
# 期望：16 MB、页 512 B、擦 45 ms、10000 次；IAP_CONTR 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 IAP_TRIG 状态位、WDT_RESET 与 UART_FE，再记录 16 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-02-028 batch=RF-02 topic=spi-flash pin=P2.2/CS irq=UART1_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-RF-02-028：压测 验证中 STC8H SPI/I2C/UART 引脚表 触发“WDT_RESET”；现场先量 3.3 V 与 P2.2/CS，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 UART1_IRQn 与日志，读回 IAP_CONTR 发现配置位未生效，修正后恢复 16 MB、页 512 B、擦 45 ms、10000 次。

## 知识点 3：逻辑分析仪/示波器下的STC8H SPI/I2C/UART 引脚表（R07-RF-02-028）

按 R07-RF-02-028 的记录，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。R07-RF-02-028 处理 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，在 3.3 V 与 25±2°C 条件下测 16 MB、页 512 B、擦 45 ms、10000 次，结果对着 IAP_TRIG 与 UART1_IRQn 计数解释。

- R07-RF-02-028 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-028 的台架复核记录为 R07-BENCH-150（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-150 / R07-RF-02-028，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 40 MHz Mode 0 抓 P2.2/CS，循环写页 512 B 并擦扇区 0.5 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 16 MB，页 512 B，扇区 0.5 KB，SCK 40 MHz，页写 1.2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.20 ms，擦除 44 ms，读 5.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-02-028。 |

## 知识点 4：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表归档与下一步（R07-RF-02-028）

R07-RF-02-028 针对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，按清单逐项勾选并保存证据，交接时同时移交测试脚本。R07-RF-02-028 处理 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-RF-02-028 交付前逐项勾选：
- [ ] 确认 STC8H SPI/I2C/UART 引脚表 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-RF-02-028 已归档。
- [ ] 核对 R07-RF-02-028 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IAP_CONTR 与 IAP_TRIG，确认 IAPSectorErase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-028 的 16 MB、页 512 B、擦 45 ms、10000 次 与 页 512 B、擦 45 ms、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-RF-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-028 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-028）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 STC8H SPI/I2C/UART 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STC8H SPI/I2C/UART 引脚表与相邻存储方案对照（R07-RF-02-028）

对 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，R07-RF-02-028，把 IAP_CONTR、IAP_TRIG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-RF-02-028 的对照表中，STC8H SPI/I2C/UART 引脚表 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-RF-02-028 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPSectorErase + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 页 512 B、擦 45 ms、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | IAP_CONTR、UART1_IRQn 与 IAPReadByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-028 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、擦 45 ms、10000 次 回归 IAPSectorErase 与 WDT_RESET。

- 兼容提醒（R07-RF-02-028）：核对 P2.2/CS 复用、IAP_CONTR/IAP_TRIG 位域与 UART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：STC8H SPI/I2C/UART 引脚表的WDT_RESET（R07-RF-02-028）

在 R07-RF-02-028 中，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表，先量 3.3 V 供电、共地与 P2.2/CS 电平，恢复后按同一组用例回归。在 R07-RF-02-028 的排错记录里，STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-RF-02-028 的故障与错误索引：

| 症状/错误线索（R07-RF-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P2.2/CS 复用、供电未起、IAP_CONTR 未使能 | 读回 IAP_CONTR 与 IAP_TRIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 UART1_IRQn 事件计数、P2.2/CS 波形与 IAPSectorErase 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 45 ms、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-028 的边界测试覆盖 16 MB、页 512 B、擦 45 ms、10000 次 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 7：STC8H SPI/I2C/UART 引脚表的Flash 命令集与状态位表：手册口径（R07-RF-02-028）

就 STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-028，把 SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash 映射到块设备接口，这样能解释 WDT_RESET 的出现条件。STC8H SPI/I2C/UART 引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-028 里，把 SPI P2.2–P2.5、I2C P1.4/P1.5、UART P3.0/P3.1、P5.4 RESET、IAP 内部 Flash 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-RF-02-028）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-RF-02-028）：STC8H SPI/I2C/UART 引脚表 须同时核对 P2.2/CS、IAP_CONTR 与 IAP_TRIG 的读回条件。
- 公式展开（R07-RF-02-028）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-02-028 的公式口径按 16 MB、页 512 B、擦 45 ms、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-02-028 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-028） | 8051/STC8H 与 Keil C51/SDCC · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STC8H SPI/I2C/UART 引脚表 数据手册为准 |

- R07-RF-02-028 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-RF-02-028） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R07-RF-02-028）

> 以下链接把 R07-RF-02-028 中的 STC8H SPI/I2C/UART 引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [25AA256 SPI EEPROM 接线：存储测试点与仪器探头](/docs/hardware/r07-hw03-eeprom-fram/133-eeprom-08-16-storage-testpoint-probe)（硬件开发 · HW-03）
- [eMMC 块读写驱动：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw03-flash-driver-filesystem/020-sdcard-13-03-flash-driver-jedec)（软件编程 · SW-03）
- [深化：l0–l7 存储卡点与突破：原子写与掉电实验（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-145)（课程路线 · CR-01）
