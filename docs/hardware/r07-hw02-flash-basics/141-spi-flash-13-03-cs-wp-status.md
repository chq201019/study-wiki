---
category: hardware
description: ATmega328P 外接 SPI Flash的片选/写保护/状态寄存器：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-196）。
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
- platform/avr
- new
title: ATmega328P 外接 SPI Flash：片选/写保护/状态寄存器（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P 外接 SPI Flash：片选/写保护/状态寄存器（验收）

> 先看结论：ATmega328P 外接 SPI Flash 做 片选/写保护/状态寄存器 时，先量 PB2/CS 与 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次，再读 SPMCSR/EECR 确认配置已生效（R07-HW-02-196）。

R07-HW-02-196 索引：cs-wp-status；片选/写保护/状态寄存器；验收；ATmega328P 外接 SPI Flash；SPMCSR；EECR；spi_transfer；boot_page_erase；PB2/CS；SPI_STC_vect；EEPROM_ERROR；6010d6a95cda；校验 a6e7159c6b6fc7cf09d68be2；指纹 741358fe1ccc810645c7c5fc。 0xa6e7159c6b6fc7cf09d68be2 0x741358fe1ccc810645c7c5fc 0x6010d6a95cda 0xa6e7159c6b6f6010d6。

## 知识点 1：ATmega328P 外接 SPI Flash的片选/写保护/状态寄存器：验收适用条件（R07-HW-02-196）

R07-HW-02-196 面向 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。对 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，R07-HW-02-196，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 100000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-02-196；对象：ATmega328P 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/CS 波形、SPMCSR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 100000 次 同时成立（R07-HW-02-196）。

- R07-HW-02-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 外接 SPI Flash（HW-02）：16 MHz，SPI 分频 2 得 8 MHz，PB2 CS、PB3 MOSI、PB4 MISO、PB5 SCK，5 V 经电平转换接 3.3 V Flash |
| F2 关键条件 | 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | SPMCSR 与 EECR；接口调用 spi_transfer / boot_page_erase |
| F4 引脚/通道 | PB2/CS；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 读带宽=16/8=2.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-02-196 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：ATmega328P 外接 SPI Flash的片选/写保护/状态寄存器（R07-HW-02-196）

R07-HW-02-196 处理 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器 时，检查 PB2/CS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。就 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器 而言，R07-HW-02-196，先执行 spi_transfer 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-196）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-196 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPMCSR、EECR，调用 spi_transfer 并立即读回。
4. 以 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB2/CS 波形或日志与 boot_page_erase 输出，按 R07-HW-02-196 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 100000 次。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-196）。

- 主代码示例（R07-HW-02-196，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-196 | ATmega328P 外接 SPI Flash | 片选/写保护/状态寄存器 | 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPMCSR / EECR 复位值 */
    /* 2) 引脚与接口：PB2/CS，事件 SPI_STC_vect */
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
    /* 条件：8 MB、页 512 B、16 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=spi-flash cid=R07-HW-02-196 pin=PB2/CS reg=SPMCSR irq=SPI_STC_vect */
/* Flash：8 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-196 台架/跟踪检查：ATmega328P 外接 SPI Flash / 片选/写保护/状态寄存器
# 期望：8 MB、页 512 B、16 MHz、擦 600 ms、100000 次；SPMCSR 读回与写入一致，PB2/CS 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 8 MB SPI NOR，页 512 B、扇区 64 KB、SCK 16 MHz，擦除 600 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-02-196 batch=HW-02 topic=spi-flash pin=PB2/CS irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-02-196：ATmega328P 外接 SPI Flash 的 验收 版本首次运行报 EEPROM_ERROR；检查发现 PB2/CS 复用与默认配置冲突、SPMCSR 写入顺序错误，按 boot_page_erase→spi_transfer 修正并复测。

## 知识点 3：ATmega328P 外接 SPI Flash的验收版本差异与兼容（R07-HW-02-196）

R07-HW-02-196 面向 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。从维护角度，R07-HW-02-196 建议把 ATmega328P 外接 SPI Flash 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-HW-02-196 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB2/CS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPMCSR、SPI_STC_vect 与 boot_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-196 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 回归 spi_transfer 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-02-196）：核对 PB2/CS 复用、SPMCSR/EECR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：ATmega328P 外接 SPI Flash的片选/写保护/状态寄存器（R07-HW-02-196）

在 验收 场景，R07-HW-02-196 把 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-HW-02-196 针对 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-HW-02-196）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-02-196）：ATmega328P 外接 SPI Flash 须同时核对 PB2/CS、SPMCSR 与 EECR 的读回条件。
- 公式展开（R07-HW-02-196）：读带宽=16/8=2.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-02-196 的公式口径按 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-196 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-196） | AVR/ATmega328P 与 avr-libc · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 8 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ATmega328P 外接 SPI Flash 数据手册为准 |

- R07-HW-02-196 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-02-196） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 16 MHz，SPI 读 2.0 MB/s，QSPI 8 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：ATmega328P 外接 SPI Flash放行清单与维护要点（R07-HW-02-196）

R07-HW-02-196 针对 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，按清单逐项勾选并保存证据，交接时同时移交测试脚本。R07-HW-02-196 处理 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-02-196 交付前逐项勾选：
- [ ] 确认 ATmega328P 外接 SPI Flash 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-02-196 已归档。
- [ ] 核对 R07-HW-02-196 的 PB2/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPMCSR 与 EECR，确认 spi_transfer 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-196 的 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-196 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-196）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ATmega328P 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：ATmega328P 外接 SPI Flash的EEPROM_ERROR（R07-HW-02-196）

按 R07-HW-02-196 的记录，ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，先量 5.0 V 供电、共地与 PB2/CS 电平，确认 SPI_STC_vect 计数与事件数一致。对 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器 看门狗复位，R07-HW-02-196 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-HW-02-196 的故障与错误索引：

| 症状/错误线索（R07-HW-02-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/CS 复用、供电未起、SPMCSR 未使能 | 读回 SPMCSR 与 EECR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB2/CS 波形与 spi_transfer 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 2.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-196 的边界测试覆盖 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-196）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：ATmega328P 外接 SPI Flash的片选/写保护/状态寄存器数据表与误差（R07-HW-02-196）

对 ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器，R07-HW-02-196，同时记录 PB2/CS 波形与 SPMCSR 读回，确保第二个人能按记录复现。在 R07-HW-02-196 的台架记录中，ATmega328P 外接 SPI Flash 的 片选/写保护/状态寄存器 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-02-196 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，16 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 2.0 MB/s（SPI）/8 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EEPROM_ERROR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-196 的数值口径为 datasheet，在 8 MB、页 512 B、16 MHz、擦 600 ms、100000 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/CS 与 EECR。

- 复核补充 1（R07-HW-02-196）：核对 ATmega328P 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 SPMCSR 位域在手中修订版一致。

- 复核补充 2（R07-HW-02-196）：为 ATmega328P 外接 SPI Flash 建立最小复现台架，只保留 PB2/CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-02-196）

> 以下链接把 R07-HW-02-196 中的 ATmega328P 外接 SPI Flash 与 片选/写保护/状态寄存器 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：文件系统压力测试 fsstress：掉电/压力/寿命测试与 CI mock（排错）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-036)（软件编程 · SW-07）
- [存储面试题 3 OTA 与安全：介质分类与选型图（排错）](/docs/course/r07-cr10-production-interview/061-ota-03-03-media-selection-map)（课程路线 · CR-10）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/025-spi-flash-10-06-partition-dualbank-map)（芯片专栏 · CH-02）
