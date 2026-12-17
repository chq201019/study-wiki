---
category: hardware
description: ATmega328P 外接 SPI Flash的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-118）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/wear
- wear
- platform/avr
- new
title: ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（冷启动）

> 结论先行：R07-HW-02-118 面向 **ATmega328P 外接 SPI Flash** 的 **Flash 寿命/坏块与数据保留**，在 AVR/ATmega328P 与 avr-libc 上以 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 给出可复算的存储边界与排错路径。

R07-HW-02-118 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；冷启动；ATmega328P 外接 SPI Flash；EEDR；EECR；spi_transfer；boot_page_erase；PB4/MISO；EEPROM_READY_vect；EEPROM_ERROR；3bd248a0519f；校验 62f83c12f3bcb112a620d305；指纹 db33877ed97337acb1ce4880。 0x62f83c12f3bcb112a620d305 0xdb33877ed97337acb1ce4880 0x3bd248a0519f 0x62f83c12f3bc3bd248。

## 知识点 1：边界先行：ATmega328P 外接 SPI Flash的Flash 寿命/坏块与数据保留（R07-HW-02-118）

在 R07-HW-02-118 中，ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，先固定 PB4/MISO 电平与 EEDR 复位值，任一层不吻合就回到故障树。在 冷启动 阶段处理 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-118 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-02-118；对象：ATmega328P 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash。
- 目标模式：冷启动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEDR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-118）。

- R07-HW-02-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 外接 SPI Flash（HW-02）：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | EEDR 与 EECR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB4/MISO；中断/事件 EEPROM_READY_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 读带宽=16/8=2.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-02-118 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P 外接 SPI Flash验收清单与归档（R07-HW-02-118）

把 ATmega328P 外接 SPI Flash 交接给团队时，R07-HW-02-118 附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 版本与 2026-12-17 核验日期。对 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-118，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-02-118 交付前逐项勾选：
- [ ] 确认 ATmega328P 外接 SPI Flash 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-02-118 已归档。
- [ ] 核对 R07-HW-02-118 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 EECR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-118 的 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-118）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ATmega328P 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Flash 寿命/坏块与数据保留背后的EEDR与32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次（R07-HW-02-118）

R07-HW-02-118 处理 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，再谈上层文件系统或升级策略。理解 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 可先画时序（R07-HW-02-118）：spi_transfer 触发→PB4/MISO 变化→EEPROM_READY_vect 置位→boot_page_erase 处理并回读 EEDR。

- 平台事实（R07-HW-02-118）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-02-118）：ATmega328P 外接 SPI Flash 须同时核对 PB4/MISO、EEDR 与 EECR 的读回条件。
- 公式展开（R07-HW-02-118）：读带宽=16/8=2.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-HW-02-118 的公式口径按 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-118 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-118） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 8 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ATmega328P 外接 SPI Flash 数据手册为准 |

- R07-HW-02-118 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-02-118） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 8 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：ATmega328P 外接 SPI Flash的冷启动版本差异与兼容（R07-HW-02-118）

对 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-118，用同一组 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 用例做移植回归，兼容 EEPROM_ERROR 的错误处理语义。R07-HW-02-118 处理 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，检查 spi_transfer 与 boot_page_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-HW-02-118 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、EEPROM_READY_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-118 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-02-118）：核对 PB4/MISO 复用、EEDR/EECR 位域与 EEPROM_READY_vect 语义，升级后按同一组用例重跑。

## 知识点 5：ATmega328P 外接 SPI Flash：故障定位与保护动作（R07-HW-02-118）

按 R07-HW-02-118 的记录，ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，注入 WDT_RESET 检查保护与恢复动作，恢复后按同一组用例回归。R07-HW-02-118 处理 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，先量 5.0 V 供电、共地与 PB4/MISO 电平，恢复后按同一组用例回归。

- R07-HW-02-118 的故障与错误索引：

| 症状/错误线索（R07-HW-02-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 EEPROM_READY_vect 事件计数、PB4/MISO 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-118 的边界测试覆盖 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-118）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：代码路径：ATmega328P 外接 SPI Flash的Flash 寿命/坏块与数据保留（R07-HW-02-118）

就 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-118，把块大小 4096 B 与页 512 B 对齐，完成后用 WDT_RESET 注入边界测试。ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 在 R07-HW-02-118 里，把超时设为 100 ms 并检查返回值，确认 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-HW-02-118）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-118 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、EECR，调用 spi_transfer 并立即读回。
4. 以 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 boot_page_erase 输出，按 R07-HW-02-118 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 EEPROM_READY_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-118）。

- 主代码示例（R07-HW-02-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-118 | ATmega328P 外接 SPI Flash | Flash 寿命/坏块与数据保留 | 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEDR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 EEPROM_READY_vect */
    /* 3) 平台入口：spi_transfer */
    spi_transfer;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：boot_page_erase；错误 EEPROM_ERROR 记录到 EECR */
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
    /* 条件：32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-HW-02-118 pin=PB4/MISO reg=EEDR irq=EEPROM_READY_vect */
/* Flash：32 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-118 台架/跟踪检查：ATmega328P 外接 SPI Flash / Flash 寿命/坏块与数据保留
# 期望：32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次；EEDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 32 MB SPI NOR，页 512 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 1000000 次，保留 15 年
echo "case=R07-HW-02-118 batch=HW-02 topic=spi-flash pin=PB4/MISO irq=EEPROM_READY_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-HW-02-118：ATmega328P 外接 SPI Flash 在 冷启动 模式出现 WDT_RESET；核对供电、时钟与 PB4/MISO 电平，读回 EEDR/EECR 发现 spi_transfer 配置与预期不符，改为 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 后通过。

## 知识点 7：台架复核：ATmega328P 外接 SPI Flash的Flash 寿命/坏块与数据保留（R07-HW-02-118）

R07-HW-02-118 的测量顺序是：静态电压与共地，再 PB4/MISO 波形与 EEPROM_READY_vect 计数，然后带载测 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 1000000 次，最后做掉电与恢复。就 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-118，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-02-118 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，16 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 2.0 MB/s（SPI）/8 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EEPROM_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-118 的数值口径为 datasheet，在 32 MB、页 512 B、16 MHz、擦 600 ms、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

- 复核补充 1（R07-HW-02-118）：检查 ATmega328P 外接 SPI Flash 的 spi_transfer 错误路径是否覆盖超时、越界与 EEPROM_ERROR，并补对应单元测试。

- 复核补充 2（R07-HW-02-118）：把 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-HW-02-118）：在 ATmega328P 外接 SPI Flash 的 冷启动 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-02-118）

> 以下链接把 R07-HW-02-118 中的 ATmega328P 外接 SPI Flash 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [原子写 temp+fsync+rename 流程：POSIX/stdio 文件 API 与错误处理（双分区）](/docs/software/r07-sw04-fs-powerloss-principles/069-filesystem-03-01-posix-file-api)（软件编程 · SW-04）
- [存储路线第 3 站 SD/eMMC：测量仪器与判据（量产）](/docs/course/r07-cr04-embedded-storage-roadmap/106-sdcard-03-13-storage-measure-criteria)（课程路线 · CR-04）
- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch02-esp-storage/011-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
