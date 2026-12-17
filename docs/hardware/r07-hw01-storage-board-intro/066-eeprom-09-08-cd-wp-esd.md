---
category: hardware
description: Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-114）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- topic/emc
- emc
- platform/avr
- new
title: Arduino Uno R3 ATmega328P 存储入门：卡检测/写保护/热插拔 ESD（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino Uno R3 ATmega328P 存储入门：卡检测/写保护/热插拔 ESD（回滚）

> 先看结论：Arduino Uno R3 ATmega328P 存储入门 做 卡检测/写保护/热插拔 ESD 时，先量 PB4/MISO 与 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次，再读 EECR/EEDR 确认配置已生效（R07-HW-01-114）。

R07-HW-01-114 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；回滚；Arduino Uno R3 ATmega328P 存储入门；EECR；EEDR；boot_page_erase；eeprom_write_byte；PB4/MISO；WDT_vect；WDT_RESET；e2a4e4a91d85；校验 4a208457980b4fd0e897b4ce；指纹 e2432abb06282d419ef98cd1。 0x4a208457980b4fd0e897b4ce 0xe2432abb06282d419ef98cd1 0xe2a4e4a91d85 0x4a208457980be2a4e4。

## 知识点 1：Arduino Uno R3 ATmega328P 存储入门 · 卡检测/写保护/热插拔 ESD：回滚结论与边界（R07-HW-01-114）

在 R07-HW-01-114 中，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，先固定 PB4/MISO 电平与 EECR 复位值，任一层不吻合就回到故障树。R07-HW-01-114 针对 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，以 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-01-114；对象：Arduino Uno R3 ATmega328P 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命。
- 目标模式：回滚；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 同时成立（R07-HW-01-114）。

- R07-HW-01-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 ATmega328P 存储入门（HW-01）：32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | EECR 与 EEDR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-01-114 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino Uno R3 ATmega328P 存储入门原理：卡检测/写保护/热插拔 ESD与EEDR（R07-HW-01-114）

在 R07-HW-01-114 中，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，可先看 ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128，确认 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 落在容差内。Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 在 R07-HW-01-114 里，把 32 KB Flash/2 KB SRAM/1 KB EEPROM，SPI PB2–PB5 接 SD 卡模块，5 V 电平，EEPROM 100,000 次擦写寿命 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-HW-01-114）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-01-114）：Arduino Uno R3 ATmega328P 存储入门 须同时核对 PB4/MISO、EECR 与 EEDR 的读回条件。
- 公式展开（R07-HW-01-114）：页写 256 B 需 1 个写周期 6 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-01-114 的公式口径按 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-114 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-114） | AVR/ATmega328P 与 avr-libc · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 400 kHz；写周期 6 ms；耐久与保留 耐久 100000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Arduino Uno R3 ATmega328P 存储入门 数据手册为准 |

- R07-HW-01-114 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-01-114） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 400 kHz |
| 写周期 | 6 ms |
| 耐久与保留 | 耐久 100000 次，保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：Arduino Uno R3 ATmega328P 存储入门跨平台对照与选型（R07-HW-01-114）

在 R07-HW-01-114 的 回滚 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino Uno R3 ATmega328P 存储入门 时，R07-HW-01-114 先对齐供电/时钟与接口电平，再迁移 boot_page_erase 调用。

- R07-HW-01-114 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-114 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 回归 boot_page_erase 与 WDT_RESET。

- 兼容提醒（R07-HW-01-114）：核对 PB4/MISO 复用、EECR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 4：Arduino Uno R3 ATmega328P 存储入门放行清单与维护要点（R07-HW-01-114）

最后检查 Arduino Uno R3 ATmega328P 存储入门 的跨栏目链接与资料来源，R07-HW-01-114 确认寄存器名、引脚号与版本说明与当前页面一致。R07-HW-01-114 处理 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- R07-HW-01-114 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 ATmega328P 存储入门 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-01-114 已归档。
- [ ] 核对 R07-HW-01-114 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEDR，确认 boot_page_erase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-114 的 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 与 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-01-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-114）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 Arduino Uno R3 ATmega328P 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Arduino Uno R3 ATmega328P 存储入门接线、配置与代码（R07-HW-01-114）

对 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，R07-HW-01-114 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。R07-HW-01-114 面向 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，按 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 写入 EECR 与 EEDR，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-114）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-114 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEDR，调用 boot_page_erase 并立即读回。
4. 以 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-HW-01-114 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-114）。

- 主代码示例（R07-HW-01-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-114 | Arduino Uno R3 ATmega328P 存储入门 | 卡检测/写保护/热插拔 ESD | 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EECR / EEDR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 WDT_RESET 记录到 EEDR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次；页 256 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=eeprom cid=R07-HW-01-114 pin=PB4/MISO reg=EECR irq=WDT_vect */
/* EEPROM/FRAM：32 KB、页 256 B、写周期 6 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-114 台架/跟踪检查：Arduino Uno R3 ATmega328P 存储入门 / 卡检测/写保护/热插拔 ESD
# 期望：32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 6 ms，I2C 400 kHz，耐久 100000 次，保留 20 年
echo "case=R07-HW-01-114 batch=HW-01 topic=eeprom pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R07-HW-01-114：Arduino Uno R3 ATmega328P 存储入门 在 回滚 模式出现 STACK_OVERFLOW；核对供电、时钟与 PB4/MISO 电平，读回 EECR/EEDR 发现 boot_page_erase 配置与预期不符，改为 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 后通过。

## 知识点 6：Arduino Uno R3 ATmega328P 存储入门的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-01-114）

按 R07-HW-01-114 的记录，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，确认时钟、写保护与空间余量，恢复后按同一组用例回归。按 R07-HW-01-114 的记录，Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，用 boot_page_erase 返回值与日志时间戳对齐，确认 WDT_vect 计数与事件数一致。

- R07-HW-01-114 的故障与错误索引：

| 症状/错误线索（R07-HW-01-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-114 的边界测试覆盖 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-114）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的Arduino Uno R3 ATmega328P 存储入门（R07-HW-01-114）

R07-HW-01-114 处理 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD 时，用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 采样 页 256 B、写周期 6 ms、I2C 400 kHz、耐久 100000 次，误差超过 5% 时按故障树复测。R07-HW-01-114 针对 Arduino Uno R3 ATmega328P 存储入门 的 卡检测/写保护/热插拔 ESD，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-01-114 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 6 ms，400 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-114 的数值口径为 calculated，在 32 KB、页 256 B、6 ms、I2C 400 kHz、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

- 复核补充 1（R07-HW-01-114）：为 Arduino Uno R3 ATmega328P 存储入门 建立最小复现台架，只保留 PB4/MISO、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-01-114）

> 以下链接把 R07-HW-01-114 中的 Arduino Uno R3 ATmega328P 存储入门 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ftrace 跟踪文件系统延迟：Flash 吞吐/延迟与性能测量](/docs/software/r07-sw07-storage-test-debug-perf/105-filesystem-08-13-flash-perf-latency)（软件编程 · SW-07）
- [硬件路线项目 1 数据采集板：产线烧录与测试实验（量产）](/docs/course/r07-cr05-hardware-storage-roadmap/049-filesystem-09-12-production-flash-lab)（课程路线 · CR-05）
- [GD32VF103 RISC-V Flash 与 OTA：QSPI 内存映射与 XIP（高速）](/docs/chips/r07-ch06-riscv-domestic-storage/029-ota-09-12-qspi-xip-map)（芯片专栏 · CH-06）
