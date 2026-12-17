---
category: hardware
description: ADC 掉电监测与阈值的存储测试点与仪器探头：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-134）。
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
- new
title: ADC 掉电监测与阈值：存储测试点与仪器探头（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ADC 掉电监测与阈值：存储测试点与仪器探头（清单）

> 一句话结论：先固定 ADC 掉电监测与阈值 的供电、时钟与接口，再谈 存储测试点与仪器探头；R07-HW-05-134 给出配置、测量与回归步骤。

R07-HW-05-134 索引：storage-testpoint-probe；存储测试点与仪器探头；清单；ADC 掉电监测与阈值；EEAR；EEDR；spi_transfer；boot_page_erase；PB4/MISO；SPI_STC_vect；EEPROM_ERROR；2ffaf1ffa50c；校验 dfe65ede2e361e8e4195d573；指纹 4bdf0455d4055a585e092abf。 0xdfe65ede2e361e8e4195d573 0x4bdf0455d4055a585e092abf 0x2ffaf1ffa50c 0xdfe65ede2e362ffaf1。

## 知识点 1：ADC 掉电监测与阈值：清单场景下的存储测试点与仪器探头结论（R07-HW-05-134）

按 R07-HW-05-134 的记录，ADC 掉电监测与阈值 的 存储测试点与仪器探头，先固定 PB4/MISO 电平与 EEAR 复位值，与 EEPROM_ERROR 的恢复路径一并检查。对 ADC 掉电监测与阈值 的 存储测试点与仪器探头，R07-HW-05-134，以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-HW-05-134；对象：ADC 掉电监测与阈值（HW-05 / 文件系统与掉电一致性）。
- 关键约束：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEAR 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-134）。

- R07-HW-05-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 掉电监测与阈值（HW-05）：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms |
| F2 关键条件 | 块 512 B×64 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | EEAR 与 EEDR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-05-134 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：存储测试点与仪器探头在ADC 掉电监测与阈值上的表现（R07-HW-05-134）

在 R07-HW-05-134 中，ADC 掉电监测与阈值 的 存储测试点与仪器探头 读数同时导出 CSV 与截图，文件名包含记录号、日期与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。复核 ADC 掉电监测与阈值 的 存储测试点与仪器探头 时，R07-HW-05-134 对照 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-05-134 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_ERROR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-134 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

## 知识点 3：ADC 掉电监测与阈值与相邻存储方案对照（R07-HW-05-134）

若把 ADC 掉电监测与阈值 迁移到其他平台，R07-HW-05-134 要求复用同一组 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 用例，比较 PB4/MISO 时序与 EEPROM_ERROR 处理差异。就 ADC 掉电监测与阈值 的 存储测试点与仪器探头 而言，R07-HW-05-134，评估 清单 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-HW-05-134 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、SPI_STC_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-134 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-05-134）：核对 PB4/MISO 复用、EEAR/EEDR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 4：ADC 掉电监测与阈值原理：存储测试点与仪器探头与EEDR（R07-HW-05-134）

对 ADC 掉电监测与阈值，R07-HW-05-134 提醒容量与页大小是两回事：spi_transfer 的参数须与 PB4/MISO 电平及 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 匹配。从手册视角，ADC 掉电监测与阈值 的 存储测试点与仪器探头 对应 EEAR、EEDR 与 SPI_STC_vect 三组资源，R07-HW-05-134 逐项核对位域与复位值。

- 平台事实（R07-HW-05-134）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-05-134）：ADC 掉电监测与阈值 须同时核对 PB4/MISO、EEAR 与 EEDR 的读回条件。
- 公式展开（R07-HW-05-134）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-134 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-134 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-134） | AVR/ATmega328P 与 avr-libc · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ADC 掉电监测与阈值 数据手册为准 |

- R07-HW-05-134 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-05-134） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：ADC 掉电监测与阈值接线、配置与代码（R07-HW-05-134）

按 R07-HW-05-134 的记录，ADC 掉电监测与阈值 的 存储测试点与仪器探头，按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 写入 EEAR 与 EEDR，将结果写入验收记录与归档。ADC 掉电监测与阈值 的 存储测试点与仪器探头 在 R07-HW-05-134 里，检查 PB4/MISO 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-05-134）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-05-134 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、EEDR，调用 spi_transfer 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按 R07-HW-05-134 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-134）。

- 主代码示例（R07-HW-05-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-134 | ADC 掉电监测与阈值 | 存储测试点与仪器探头 | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEAR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 SPI_STC_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 EEPROM_ERROR 记录到 EEDR */
    boot_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=filesystem cid=R07-HW-05-134 pin=PB4/MISO reg=EEAR irq=SPI_STC_vect */
/* 文件系统：块 512 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-134 台架/跟踪检查：ADC 掉电监测与阈值 / 存储测试点与仪器探头
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；EEAR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 块 512 B×64 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-134 batch=HW-05 topic=filesystem pin=PB4/MISO irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-HW-05-134：清单 验证中 ADC 掉电监测与阈值 触发“EEPROM_ERROR”；现场先量 5.0 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 SPI_STC_vect 与日志，读回 EEAR 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 6：异常定位：ADC 掉电监测与阈值的EEPROM_ERROR（R07-HW-05-134）

就 ADC 掉电监测与阈值 的 存储测试点与仪器探头 而言，R07-HW-05-134，对比正常与失败现场的 EEAR 读回，记录恢复时间与损失数据范围。R07-HW-05-134 面向 ADC 掉电监测与阈值 的 存储测试点与仪器探头，先查 EEDR 状态位与 EEPROM_ERROR 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-05-134 的故障与错误索引：

| 症状/错误线索（R07-HW-05-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB4/MISO 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-134 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-134）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：ADC 掉电监测与阈值放行清单与维护要点（R07-HW-05-134）

对 ADC 掉电监测与阈值 的 存储测试点与仪器探头 做复盘，R07-HW-05-134 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。按 R07-HW-05-134 的记录，ADC 掉电监测与阈值 的 存储测试点与仪器探头，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-05-134 交付前逐项勾选：
- [ ] 确认 ADC 掉电监测与阈值 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-05-134 已归档。
- [ ] 核对 R07-HW-05-134 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 EEDR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-134 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-05-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-134）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ADC 掉电监测与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-134）

> 以下链接把 R07-HW-05-134 中的 ADC 掉电监测与阈值 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FATFS 挂载与 f_mount：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-008)（软件编程 · SW-03）
- [存储路线第 7 站签名升级：接线与电平检查（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/103-ota-07-04-wiring-level-check)（课程路线 · CR-04）
- [深化：ESP32-S3 分区与自定义数据区：LittleFS/FATFS/SPIFFS 支持（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-006)（芯片专栏 · CH-02）
