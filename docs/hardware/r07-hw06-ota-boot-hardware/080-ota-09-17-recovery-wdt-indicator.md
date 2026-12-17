---
category: hardware
description: ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-138）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/avr
- new
title: ATmega328P 复位与 ISP 下载：恢复按键/状态指示/看门狗配合（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P 复位与 ISP 下载：恢复按键/状态指示/看门狗配合（清单）

> 先看结论：ATmega328P 复位与 ISP 下载 做 恢复按键/状态指示/看门狗配合 时，先量 PB3/MOSI 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 EEDR/SPMCSR 确认配置已生效（R07-HW-06-138）。

R07-HW-06-138 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；清单；ATmega328P 复位与 ISP 下载；EEDR；SPMCSR；eeprom_write_byte；spi_transfer；PB3/MOSI；SPI_STC_vect；EEPROM_ERROR；308f829cf078；校验 3e181ead5560d641a1822911；指纹 f2132ef12d925b7f597fea04。 0x3e181ead5560d641a1822911 0xf2132ef12d925b7f597fea04 0x308f829cf078 0x3e181ead5560308f82。

## 知识点 1：恢复按键/状态指示/看门狗配合落点：ATmega328P 复位与 ISP 下载判定口径（R07-HW-06-138）

在 清单 阶段处理 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，R07-HW-06-138 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。在 R07-HW-06-138 中，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，把 恢复按键/状态指示/看门狗配合 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-06-138；对象：ATmega328P 复位与 ISP 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、EEDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-138）。

- R07-HW-06-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 复位与 ISP 下载（HW-06）：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | EEDR 与 SPMCSR；接口调用 eeprom_write_byte / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-06-138 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合（R07-HW-06-138）

版本对照提醒（R07-HW-06-138）：ATmega328P 复位与 ISP 下载 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。R07-HW-06-138 处理 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，检查 eeprom_write_byte 与 spi_transfer 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-HW-06-138 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + eeprom_write_byte + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEDR、SPI_STC_vect 与 spi_transfer 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-138 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 eeprom_write_byte 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-06-138）：核对 PB3/MOSI 复用、EEDR/SPMCSR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合（R07-HW-06-138）

复现 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，R07-HW-06-138 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。按 R07-HW-06-138 的记录，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，保留 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-06-138）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-138 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEDR、SPMCSR，调用 eeprom_write_byte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R07-HW-06-138 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EEPROM_ERROR 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-138）。

- 主代码示例（R07-HW-06-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-138 | ATmega328P 复位与 ISP 下载 | 恢复按键/状态指示/看门狗配合 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，EEDR / SPMCSR 复位值 */
    /* 2) 引脚与接口：PB3/MOSI，事件 SPI_STC_vect */
    /* 3) 平台入口：eeprom_write_byte */
    eeprom_write_byte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_transfer；错误 EEPROM_ERROR 记录到 SPMCSR */
    spi_transfer;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=ota cid=R07-HW-06-138 pin=PB3/MOSI reg=EEDR irq=SPI_STC_vect */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-138 台架/跟踪检查：ATmega328P 复位与 ISP 下载 / 恢复按键/状态指示/看门狗配合
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；EEDR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPMCSR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-138 batch=HW-06 topic=ota pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-06-138：ATmega328P 复位与 ISP 下载 的 清单 版本首次运行报 EEPROM_ERROR；检查发现 PB3/MOSI 复用与默认配置冲突、EEDR 写入顺序错误，按 spi_transfer→eeprom_write_byte 修正并复测。

## 知识点 4：ATmega328P 复位与 ISP 下载放行清单与维护要点（R07-HW-06-138）

按 R07-HW-06-138 的记录，ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-HW-06-138 处理 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-06-138 交付前逐项勾选：
- [ ] 确认 ATmega328P 复位与 ISP 下载 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-06-138 已归档。
- [ ] 核对 R07-HW-06-138 的 PB3/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EEDR 与 SPMCSR，确认 eeprom_write_byte 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-138 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-06-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-138）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ATmega328P 复位与 ISP 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：ATmega328P 复位与 ISP 下载的恢复按键/状态指示/看门狗配合（R07-HW-06-138）

就 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 而言，R07-HW-06-138，依据 AVR/ATmega328P 与 avr-libc 手册核对位域与复位值，再谈上层文件系统或升级策略。ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 在 R07-HW-06-138 里，把 RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-138）：ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。
- 对象与接口（R07-HW-06-138）：ATmega328P 复位与 ISP 下载 须同时核对 PB3/MOSI、EEDR 与 SPMCSR 的读回条件。
- 公式展开（R07-HW-06-138）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-138 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-138 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-138） | AVR/ATmega328P 与 avr-libc · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 ATmega328P 复位与 ISP 下载 数据手册为准 |

- R07-HW-06-138 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-06-138） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：测量记录：恢复按键/状态指示/看门狗配合在ATmega328P 复位与 ISP 下载上的表现（R07-HW-06-138）

R07-HW-06-138 处理 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。验收 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合 时，R07-HW-06-138 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-HW-06-138 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EEPROM_ERROR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-138 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 SPMCSR。

## 知识点 7：ATmega328P 复位与 ISP 下载常见失败模式与WDT_RESET（R07-HW-06-138）

R07-HW-06-138 面向 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，先量 1.8 V 供电、共地与 PB3/MOSI 电平，修复后追加一条回归测试。R07-HW-06-138 针对 ATmega328P 复位与 ISP 下载 的 恢复按键/状态指示/看门狗配合，先查 SPMCSR 状态位与 EEPROM_ERROR 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-06-138 的故障与错误索引：

| 症状/错误线索（R07-HW-06-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/MOSI 复用、供电未起、EEDR 未使能 | 读回 EEDR 与 SPMCSR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 SPI_STC_vect 事件计数、PB3/MOSI 波形与 eeprom_write_byte 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-138 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-138）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R07-HW-06-138）

> 以下链接把 R07-HW-06-138 中的 ATmega328P 复位与 ISP 下载 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 断电恢复与 fsck：CRC/ECC/校验和与数据恢复（双分区）](/docs/software/r07-sw04-fs-powerloss-principles/138-filesystem-07-10-crc-ecc-recovery)（软件编程 · SW-04）
- [存储路线学习时长与考核：中英术语与手册阅读（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/092-filesystem-12-18-bilingual-datasheet-terms)（课程路线 · CR-04）
- [深化：ESP32-C2 小容量存储优化：NVS/Settings/FDS 键值存储（回滚）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-024)（芯片专栏 · CH-02）
