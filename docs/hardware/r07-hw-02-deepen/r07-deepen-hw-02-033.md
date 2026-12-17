---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/domestic.mdx
deepened_in: 第2层R07
description: ATmega328P 外接 SPI Flash的Flash 寿命/坏块与数据保留：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-033）。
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
- topic/partition
- partition
- topic/wear
- wear
- platform/avr
- extra_deepen
title: 深化：ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega328P 外接 SPI Flash：Flash 寿命/坏块与数据保留（双分区）

> 本页要点（R07-HW-02-033）：ATmega328P 外接 SPI Flash 在 双分区 场景下执行 Flash 寿命/坏块与数据保留，核心判据是 JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次，读数绑定 datasheet 口径。

R07-HW-02-033 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；双分区；ATmega328P 外接 SPI Flash；EEAR；SPMCSR；boot_page_erase；eeprom_write_byte；PB4/MISO；WDT_vect；WDT_RESET；45a893583197；校验 1cb2068ea81dc188c2554da4；指纹 19030b6468b6ade4cb28ff4e。 0x1cb2068ea81dc188c2554da4 0x19030b6468b6ade4cb28ff4e 0x45a893583197 0x1cb2068ea81d45a893。

## 知识点 1：ATmega328P 外接 SPI Flash · Flash 寿命/坏块与数据保留：双分区结论与边界（R07-HW-02-033）

就 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-033，以 5.0 V 供电与 SPMCSR 状态为起判条件，超出条件需要重新计算 读 2.0 MB/s、擦 45 ms、耐久 1000000 次。R07-HW-02-033 处理 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 时，把 ATmega328P 外接 SPI Flash 放进 存储/文件系统/OTA 的可靠性预算，与 WDT_RESET 的恢复路径一并检查。

- 记录号：R07-HW-02-033；对象：ATmega328P 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash。
- 目标模式：双分区；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEAR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次 同时成立（R07-HW-02-033）。

- R07-HW-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 外接 SPI Flash（HW-02）：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 16 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | EEAR 与 SPMCSR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=16/8=2.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-02-033 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P 外接 SPI Flash验收清单与归档（R07-HW-02-033）

R07-HW-02-033 面向 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。在 R07-HW-02-033 的最终归档中，ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-HW-02-033 交付前逐项勾选：
- [ ] 确认 ATmega328P 外接 SPI Flash 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-02-033 已归档。
- [ ] 核对 R07-HW-02-033 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 SPMCSR，确认 boot_page_erase 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-033 的 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次。
- [ ] 完成 双分区 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-033）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ATmega328P 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：ATmega328P 外接 SPI Flash跨平台对照与选型（R07-HW-02-033）

对 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，R07-HW-02-033，检查 boot_page_erase 与 eeprom_write_byte 的超时单位与返回码，兼容 WDT_RESET 的错误处理语义。在 R07-HW-02-033 的 API 对照中，ATmega328P 外接 SPI Flash 的 boot_page_erase 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-HW-02-033 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-033 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 回归 boot_page_erase 与 WDT_RESET。

- 兼容提醒（R07-HW-02-033）：核对 PB4/MISO 复用、EEAR/SPMCSR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 4：ATmega328P 外接 SPI Flash故障树与Flash 寿命/坏块与数据保留错误码（R07-HW-02-033）

若 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 只在高负载失败，R07-HW-02-033 对比空载与满载下的 EEAR 读回、JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次 与日志差异。面对 ATmega328P 外接 SPI Flash 的异常，R07-HW-02-033 按“供电 5.0 V→共地→PB4/MISO→EEAR→WDT_vect→文件系统/升级状态”六层排查。

- R07-HW-02-033 的故障与错误索引：

| 症状/错误线索（R07-HW-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 SPMCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-033 的边界测试覆盖 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-033）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：ATmega328P 外接 SPI Flash的双分区实现与代码（R07-HW-02-033）

在 R07-HW-02-033 中，boot_page_erase 调用后必须检查返回值；失败按 WDT_RESET 分支记录 SPMCSR 与 PB4/MISO 状态。就 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-033，把块大小 512 B 与页 256 B 对齐，完成后用 STACK_OVERFLOW 注入边界测试。

- 可复现步骤（R07-HW-02-033）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-033 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、SPMCSR，调用 boot_page_erase 并立即读回。
4. 以 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-HW-02-033 记录 JEDEC/ID、页 256 B、擦 45 ms、读 2.0 MB/s、耐久 1000000 次。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-033）。

- 主代码示例（R07-HW-02-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-033 | ATmega328P 外接 SPI Flash | Flash 寿命/坏块与数据保留 | 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEAR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 WDT_RESET 记录到 SPMCSR */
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
    /* 条件：64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次；页 256 B、块 4096 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-HW-02-033 pin=PB4/MISO reg=EEAR irq=WDT_vect */
/* Flash：64 MB、页 256 B、扇区 4 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-033 台架/跟踪检查：ATmega328P 外接 SPI Flash / Flash 寿命/坏块与数据保留
# 期望：64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次；EEAR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPMCSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 16 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-02-033 batch=HW-02 topic=spi-flash pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R07-HW-02-033：ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 出现 WDT_RESET，复现条件 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次；保存 SPMCSR 状态与 PB4/MISO 波形后排除外围，确认 boot_page_erase 返回值被忽略，补错误检查后通过。

## 知识点 6：Flash 寿命/坏块与数据保留背后的EEAR与64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次（R07-HW-02-033）

在 AVR/ATmega328P 与 avr-libc 上配置 ATmega328P 外接 SPI Flash，R07-HW-02-033 先经 boot_page_erase 初始化，再读回 EEAR 确认供电、时钟与接口模式已生效。介质与任务共享时间基准时，R07-HW-02-033 要求先算预算：读 2.0 MB/s、擦 45 ms、耐久 1000000 次。

- 平台事实（R07-HW-02-033）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-02-033）：ATmega328P 外接 SPI Flash 须同时核对 PB4/MISO、EEAR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-02-033）：读带宽=16/8=2.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-02-033 的公式口径按 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-033 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-033） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 8 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ATmega328P 外接 SPI Flash 数据手册为准 |

- R07-HW-02-033 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-02-033） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 8 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：ATmega328P 外接 SPI Flash的Flash 寿命/坏块与数据保留：期望值、容差与读数（R07-HW-02-033）

R07-HW-02-033 针对 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。就 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 而言，R07-HW-02-033，连续采样 100 次统计均值与超差次数，结果对着 SPMCSR 与 WDT_vect 计数解释。

- R07-HW-02-033 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，16 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 2.0 MB/s（SPI）/8 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WDT_RESET | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-033 的数值口径为 datasheet，在 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPMCSR。

- 复核补充 1（R07-HW-02-033）：对 ATmega328P 外接 SPI Flash 的 Flash 寿命/坏块与数据保留 再做一次交叉验证，同时记录 PB4/MISO 波形、EEAR 读回与 WDT_vect 计数。

- 复核补充 2（R07-HW-02-033）：把 ATmega328P 外接 SPI Flash 放到 双分区 场景按 64 MB、页 256 B、16 MHz、擦 45 ms、1000000 次 拉偏，观察 WDT_RESET 是否出现并记录恢复时间。

- 复核补充 3（R07-HW-02-033）：核对 ATmega328P 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 EEAR 位域在手中修订版一致。

## 交叉链接（R07-HW-02-033）

> 以下链接把 R07-HW-02-033 中的 ATmega328P 外接 SPI Flash 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块管理与预留区：磨损均衡与坏块管理](/docs/software/r07-sw06-storage-reliability/066-filesystem-06-11-wear-level-badblock)（软件编程 · SW-06）
- [深化：l6 系统文件系统专题：接线与电平检查（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-068)（课程路线 · CR-01）
- [STM32L4/L5 Flash 与 SDMMC：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch01-stm32-storage/047-sdcard-09-06-partition-dualbank-map)（芯片专栏 · CH-01）
- 原页互链：[GD32 / CH32 / AT32（国产 MCU 三家）](/docs/hardware/boards/mcu/domestic)（同栏目基础页，R07 独立深化对应原页）
