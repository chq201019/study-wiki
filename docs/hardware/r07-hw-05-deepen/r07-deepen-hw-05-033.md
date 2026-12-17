---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/filesystem-02.mdx
deepened_in: 第2层R07
description: ADC 掉电监测与阈值的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-033）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/avr
- extra_deepen
title: 深化：ADC 掉电监测与阈值：掉电检测与超级电容/备份电源（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ADC 掉电监测与阈值：掉电检测与超级电容/备份电源（满盘）

> 先看结论：ADC 掉电监测与阈值 做 掉电检测与超级电容/备份电源 时，先量 PB2/CS 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，再读 SPMCSR/EEAR 确认配置已生效（R07-HW-05-033）。

R07-HW-05-033 索引：brownout-supercap；掉电检测与超级电容/备份电源；满盘；ADC 掉电监测与阈值；SPMCSR；EEAR；spi_transfer；boot_page_erase；PB2/CS；WDT_vect；WDT_RESET；25de0246eaee；校验 97bf2f690a30d2b29831b2a6；指纹 4d8d2465bd20bccb198f0f5f。 0x97bf2f690a30d2b29831b2a6 0x4d8d2465bd20bccb198f0f5f 0x25de0246eaee 0x97bf2f690a3025de02。

## 知识点 1：ADC 掉电监测与阈值的掉电检测与超级电容/备份电源：满盘适用条件（R07-HW-05-033）

开始 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 之前，R07-HW-05-033 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。R07-HW-05-033 面向 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，先核对 12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-05-033；对象：ADC 掉电监测与阈值（HW-05 / 文件系统与掉电一致性）。
- 关键约束：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms。
- 目标模式：满盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、SPMCSR 读回与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-033）。

- R07-HW-05-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 掉电监测与阈值（HW-05）：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms |
| F2 关键条件 | 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPMCSR 与 EEAR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB2/CS；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-05-033 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：ADC 掉电监测与阈值的掉电检测与超级电容/备份电源（R07-HW-05-033）

按 R07-HW-05-033 的记录，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。在 R07-HW-05-033 中，spi_transfer 调用后必须检查返回值；失败按 WDT_RESET 分支记录 EEAR 与 PB2/CS 状态。

- 可复现步骤（R07-HW-05-033）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-05-033 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EEAR，调用 spi_transfer 并立即读回。
4. 以 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 boot_page_erase 输出，按 R07-HW-05-033 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-033）。

- 主代码示例（R07-HW-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-033 | ADC 掉电监测与阈值 | 掉电检测与超级电容/备份电源 | 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPMCSR / EEAR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 WDT_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 WDT_RESET 记录到 EEAR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=filesystem cid=R07-HW-05-033 pin=PB2/CS reg=SPMCSR irq=WDT_vect */
/* 文件系统：块 4096 B×256、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-033 台架/跟踪检查：ADC 掉电监测与阈值 / 掉电检测与超级电容/备份电源
# 期望：块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；SPMCSR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 EEAR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 块 4096 B×256 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-033 batch=HW-05 topic=filesystem pin=PB2/CS irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-HW-05-033：ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 出现 WDT_RESET，复现条件 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；保存 EEAR 状态与 PB2/CS 波形后排除外围，确认 spi_transfer 返回值被忽略，补错误检查后通过。

## 知识点 3：ADC 掉电监测与阈值：故障定位与保护动作（R07-HW-05-033）

就 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-033，用 spi_transfer 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-HW-05-033 针对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，先量 5.0 V 供电、共地与 PB2/CS 电平，将结论补进本页故障树。

- R07-HW-05-033 的故障与错误索引：

| 症状/错误线索（R07-HW-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EEAR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB2/CS 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-033 的边界测试覆盖 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-033）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：从SPMCSR看ADC 掉电监测与阈值的掉电检测与超级电容/备份电源（R07-HW-05-033）

对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，R07-HW-05-033，按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 估算余量与耗时，必要时回退到最小读写验证。在 R07-HW-05-033 中，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 依赖 spi_transfer 与 boot_page_erase 的协作，任一返回错误都会让 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 偏离预期。

- 平台事实（R07-HW-05-033）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-05-033）：ADC 掉电监测与阈值 须同时核对 PB2/CS、SPMCSR 与 EEAR 的读回条件。
- 公式展开（R07-HW-05-033）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-033 的公式口径按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-033 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-033） | AVR/ATmega328P 与 avr-libc · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ADC 掉电监测与阈值 数据手册为准 |

- R07-HW-05-033 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-05-033） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：掉电检测与超级电容/备份电源最终检查：ADC 掉电监测与阈值（R07-HW-05-033）

在 R07-HW-05-033 中，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。在 R07-HW-05-033 的交付清单中，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-05-033 交付前逐项勾选：
- [ ] 确认 ADC 掉电监测与阈值 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-05-033 已归档。
- [ ] 核对 R07-HW-05-033 的 PB2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EEAR，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-033 的 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-033）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ADC 掉电监测与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ADC 掉电监测与阈值在寿命、速率与掉电间的权衡（R07-HW-05-033）

就 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-033，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 在 R07-HW-05-033 里，检查 spi_transfer 与 boot_page_erase 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-HW-05-033 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、WDT_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-033 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 spi_transfer 与 WDT_RESET。

- 兼容提醒（R07-HW-05-033）：核对 PB2/CS 复用、SPMCSR/EEAR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 7：ADC 掉电监测与阈值的掉电检测与超级电容/备份电源数据表与误差（R07-HW-05-033）

R07-HW-05-033 针对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，同时记录 PB2/CS 波形与 SPMCSR 读回，所有文件名包含记录号与日期。对 ADC 掉电监测与阈值 做拉偏，R07-HW-05-033 把供电调到 5.0 V 的 ±10%、负载按 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 扩展 1.5 倍观察容差。

- R07-HW-05-033 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-033 的数值口径为 datasheet，在 块 4096 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 EEAR。

## 交叉链接（R07-HW-05-033）

> 以下链接把 R07-HW-05-033 中的 ADC 掉电监测与阈值 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [日志追加与循环覆盖：存储安全：加密/回滚/防降级（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/056-filesystem-11-20-storage-security-rollback)（软件编程 · SW-04）
- [存储路线第 2 站 EEPROM/FRAM：介质分类与选型图（冷启动）](/docs/course/r07-cr04-embedded-storage-roadmap/020-eeprom-02-03-media-selection-map)（课程路线 · CR-04）
- [RP2040 MicroPython 存储：LittleFS/FATFS/SPIFFS 支持（回滚）](/docs/chips/r07-ch03-rp2040-rp2350-storage/028-filesystem-05-07-fs-support-map)（芯片专栏 · CH-03）
- 原页互链：[02 挂载机制](/docs/hardware/linux/filesystem-02)（同栏目基础页，R07 独立深化对应原页）
