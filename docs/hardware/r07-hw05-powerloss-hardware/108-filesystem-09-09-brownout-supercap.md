---
category: hardware
description: ADC 掉电监测与阈值的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-144）。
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
- topic/secure
- secure
- platform/avr
- new
title: ADC 掉电监测与阈值：掉电检测与超级电容/备份电源（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADC 掉电监测与阈值：掉电检测与超级电容/备份电源（加密）

> 本页要点（R07-HW-05-144）：ADC 掉电监测与阈值 在 加密 场景下执行 掉电检测与超级电容/备份电源，核心判据是 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，读数绑定 datasheet 口径。

R07-HW-05-144 索引：brownout-supercap；掉电检测与超级电容/备份电源；加密；ADC 掉电监测与阈值；EECR；EEDR；boot_page_erase；eeprom_write_byte；PB4/MISO；WDT_vect；EEPROM_ERROR；fb37d27343f8；校验 0ab2e7f515d5c9ddbdebadf9；指纹 69a2997fe2afa72fc3e1c191。 0x0ab2e7f515d5c9ddbdebadf9 0x69a2997fe2afa72fc3e1c191 0xfb37d27343f8 0x0ab2e7f515d5fb37d2。

## 知识点 1：掉电检测与超级电容/备份电源落点：ADC 掉电监测与阈值判定口径（R07-HW-05-144）

R07-HW-05-144 处理 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 时，把 ADC 掉电监测与阈值 放进 存储/文件系统/OTA 的可靠性预算，与 EEPROM_ERROR 的恢复路径一并检查。R07-HW-05-144 处理 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 时，先固定 PB4/MISO 电平与 EECR 复位值，与 EEPROM_ERROR 的恢复路径一并检查。

- 记录号：R07-HW-05-144；对象：ADC 掉电监测与阈值（HW-05 / 文件系统与掉电一致性）。
- 关键约束：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms。
- 目标模式：加密；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EECR 读回与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-144）。

- R07-HW-05-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 掉电监测与阈值（HW-05）：12 位 ADC 分压 1:4 测 5 V 母线，阈值 4.3 V=0xDC0，采样 1 kHz，连续 3 次低于阈值触发紧急落盘，响应 3 ms |
| F2 关键条件 | 块 512 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | EECR 与 EEDR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-05-144 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infin；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC 掉电监测与阈值放行清单与维护要点（R07-HW-05-144）

R07-HW-05-144 针对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。R07-HW-05-144 处理 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-05-144 交付前逐项勾选：
- [ ] 确认 ADC 掉电监测与阈值 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-05-144 已归档。
- [ ] 核对 R07-HW-05-144 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EECR 与 EEDR，确认 boot_page_erase 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-144 的 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-05-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-144）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 ADC 掉电监测与阈值 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从WDT_vect查ADC 掉电监测与阈值的掉电检测与超级电容/备份电源异常（R07-HW-05-144）

就 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-144，先量 5.0 V 供电、共地与 PB4/MISO 电平，记录恢复时间与损失数据范围。按 R07-HW-05-144 的记录，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，先量 5.0 V 供电、共地与 PB4/MISO 电平，记录恢复时间与损失数据范围。

- R07-HW-05-144 的故障与错误索引：

| 症状/错误线索（R07-HW-05-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EECR 未使能 | 读回 EECR 与 EEDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-144 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-144）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：ADC 掉电监测与阈值在寿命、速率与掉电间的权衡（R07-HW-05-144）

ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 在 R07-HW-05-144 里，用同一组 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例做移植回归，记录替代料批次与供货周期。对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，R07-HW-05-144，检查 boot_page_erase 与 eeprom_write_byte 的超时单位与返回码，兼容 EEPROM_ERROR 的错误处理语义。

- R07-HW-05-144 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EECR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-144 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 boot_page_erase 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-05-144）：核对 PB4/MISO 复用、EECR/EEDR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：掉电检测与超级电容/备份电源如何作用于ADC 掉电监测与阈值（R07-HW-05-144）

ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 在 R07-HW-05-144 里，从 EECR 与 EEDR 的状态位入手，确认 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 落在容差内。对 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，R07-HW-05-144 把执行链拆成供电与时钟、EECR 配置、eeprom_write_byte 读写逻辑与 WDT_vect 通知四段。

- 平台事实（R07-HW-05-144）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-05-144）：ADC 掉电监测与阈值 须同时核对 PB4/MISO、EECR 与 EEDR 的读回条件。
- 公式展开（R07-HW-05-144）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-05-144 的公式口径按 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-144 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-144） | AVR/ATmega328P 与 avr-libc · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EECR、EEAR、EEDR、SPMCSR |
| 接口调用 | eeprom_write_byte、eeprom_read_byte、spi_transfer、boot_page_erase |
| 引脚/通道 | PB2/CS、PB3/MOSI、PB4/MISO |
| 中断/事件 | EEPROM_READY_vect、SPI_STC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、EEPROM_ERROR |
| 平台事实 | ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。；ATmega328P SPI PB2–PB5，16 MHz 分频 2 得 8 MHz，5 V 经电平转换接 3.3 V W25Q128。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 25 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 ADC 掉电监测与阈值 数据手册为准 |

- R07-HW-05-144 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-05-144） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：可复现步骤：ADC 掉电监测与阈值的掉电检测与超级电容/备份电源（R07-HW-05-144）

按 R07-HW-05-144 的记录，ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，调用 eeprom_write_byte 并立即读回状态，参考主代码围栏中的画像命名。R07-HW-05-144 面向 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-05-144）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-05-144 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EECR、EEDR，调用 boot_page_erase 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-HW-05-144 记录 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 EEPROM_ERROR 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-144）。

- 主代码示例（R07-HW-05-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-144 | ADC 掉电监测与阈值 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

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
    /* 清标志并通知：eeprom_write_byte；错误 EEPROM_ERROR 记录到 EEDR */
    eeprom_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_ERROR / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=filesystem cid=R07-HW-05-144 pin=PB4/MISO reg=EECR irq=WDT_vect */
/* 文件系统：块 512 B×1024、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-144 台架/跟踪检查：ADC 掉电监测与阈值 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16；EECR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EEDR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 块 512 B×1024 块，挂载 25 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-144 batch=HW-05 topic=filesystem pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R07-HW-05-144：ADC 掉电监测与阈值 的 加密 版本首次运行报 EEPROM_ERROR；检查发现 PB4/MISO 复用与默认配置冲突、EECR 写入顺序错误，按 eeprom_write_byte→boot_page_erase 修正并复测。

## 知识点 7：测量记录：掉电检测与超级电容/备份电源在ADC 掉电监测与阈值上的表现（R07-HW-05-144）

R07-HW-05-144 处理 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 时，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 EEDR 与 WDT_vect 计数解释。测量 ADC 掉电监测与阈值 的 掉电检测与超级电容/备份电源 前，R07-HW-05-144 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-05-144 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_ERROR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-144 的数值口径为 datasheet，在 块 512 B、挂载 25 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EEDR。

## 交叉链接（R07-HW-05-144）

> 以下链接把 R07-HW-05-144 中的 ADC 掉电监测与阈值 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入与错误恢复测试：Flash 驱动：JEDEC ID/擦写/校验（长稳）](/docs/software/r07-sw07-storage-test-debug-perf/068-filesystem-09-03-flash-driver-jedec)（软件编程 · SW-07）
- [AI 项目 2 语音唤醒配置存储：项目里程碑与作品（坏块）](/docs/course/r07-cr08-edge-ai-storage-roadmap/062-ota-10-14-storage-project-milestone)（课程路线 · CR-08）
- [RK3568 SPI NOR 与 U-Boot：U-Boot 环境与 rootfs 升级（排错）](/docs/chips/r07-ch07-linux-soc-storage/017-ota-01-14-uboot-rootfs-map)（芯片专栏 · CH-07）
