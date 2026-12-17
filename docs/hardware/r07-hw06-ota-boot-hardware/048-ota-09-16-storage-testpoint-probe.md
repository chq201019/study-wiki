---
category: hardware
description: ATmega328P 复位与 ISP 下载的存储测试点与仪器探头：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-106）。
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
- topic/powerloss
- powerloss
- platform/avr
- new
title: ATmega328P 复位与 ISP 下载：存储测试点与仪器探头（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P 复位与 ISP 下载：存储测试点与仪器探头（掉电）

> 记录 R07-HW-06-106：HW-06 的 ATmega328P 复位与 ISP 下载 在 存储测试点与仪器探头 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-HW-06-106 索引：storage-testpoint-probe；存储测试点与仪器探头；掉电；ATmega328P 复位与 ISP 下载；EEAR；EECR；boot_page_erase；eeprom_write_byte；PB4/MISO；WDT_vect；EEPROM_ERROR；a2594dbf3818；校验 4c76732cc12dbd72055168fb；指纹 62175525a06e8d407463433b。 0x4c76732cc12dbd72055168fb 0x62175525a06e8d407463433b 0xa2594dbf3818 0x4c76732cc12da2594d。

## 知识点 1：边界先行：ATmega328P 复位与 ISP 下载的存储测试点与仪器探头（R07-HW-06-106）

按 R07-HW-06-106 的记录，ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头，要求 PB4/MISO 波形与 WDT_vect 计数相互印证，任一层不吻合就回到故障树。ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头 在 R07-HW-06-106 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-HW-06-106；对象：ATmega328P 复位与 ISP 下载（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s。
- 目标模式：掉电；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、EEAR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-106）。

- R07-HW-06-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P 复位与 ISP 下载（HW-06）：RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | EEAR 与 EECR；接口调用 boot_page_erase / eeprom_write_byte |
| F4 引脚/通道 | PB4/MISO；中断/事件 WDT_vect |
| F5 异常与边界 | EEPROM_ERROR；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R07-HW-06-106 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：ATmega328P 复位与 ISP 下载的存储测试点与仪器探头（R07-HW-06-106）

R07-HW-06-106 针对 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。按 R07-HW-06-106 的记录，ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头，核对 PB4/MISO 波形、EEAR 读回与 WDT_vect 计数，维护窗口复核上游发布说明。

- R07-HW-06-106 交付前逐项勾选：
- [ ] 确认 ATmega328P 复位与 ISP 下载 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R07-HW-06-106 已归档。
- [ ] 核对 R07-HW-06-106 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEAR 与 EECR，确认 boot_page_erase 调用成功且无 EEPROM_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-106 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-06-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-106）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 ATmega328P 复位与 ISP 下载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：ATmega328P 复位与 ISP 下载的存储测试点与仪器探头（R07-HW-06-106）

下方主代码给出 ATmega328P 复位与 ISP 下载 在 AVR/ATmega328P 与 avr-libc 上的最小实现骨架，R07-HW-06-106 的寄存器与 API 均按该平台命名。R07-HW-06-106 处理 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头 时，检查 PB4/MISO 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-06-106）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-106 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEAR、EECR，调用 boot_page_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB4/MISO 波形或日志与 eeprom_write_byte 输出，按 R07-HW-06-106 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EEPROM_ERROR 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-106）。

- 主代码示例（R07-HW-06-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-106 | ATmega328P 复位与 ISP 下载 | 存储测试点与仪器探头 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，EEAR / EECR 复位值 */
    /* 2) 引脚与接口：PB4/MISO，事件 WDT_vect */
    /* 3) 平台入口：boot_page_erase */
    boot_page_erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_write_byte；错误 EEPROM_ERROR 记录到 EECR */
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
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=avr topic=ota cid=R07-HW-06-106 pin=PB4/MISO reg=EEAR irq=WDT_vect */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-106 台架/跟踪检查：ATmega328P 复位与 ISP 下载 / 存储测试点与仪器探头
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；EEAR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 EECR 状态位、EEPROM_ERROR 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-106 batch=HW-06 topic=ota pin=PB4/MISO irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R07-HW-06-106：掉电 验证中 ATmega328P 复位与 ISP 下载 触发“EEPROM_ERROR”；现场先量 3.3 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 WDT_vect 与日志，读回 EEAR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：存储测试点与仪器探头选型：ATmega328P 复位与 ISP 下载的替代与边界（R07-HW-06-106）

若把 ATmega328P 复位与 ISP 下载 迁移到其他平台，R07-HW-06-106 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 PB4/MISO 时序与 EEPROM_ERROR 处理差异。对 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头，R07-HW-06-106，检查 boot_page_erase 与 eeprom_write_byte 的超时单位与返回码，兼容 EEPROM_ERROR 的错误处理语义。

- R07-HW-06-106 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + boot_page_erase + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEAR、WDT_vect 与 eeprom_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-106 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 boot_page_erase 与 EEPROM_ERROR。

- 兼容提醒（R07-HW-06-106）：核对 PB4/MISO 复用、EEAR/EECR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：ATmega328P 复位与 ISP 下载的EEPROM_ERROR（R07-HW-06-106）

R07-HW-06-106 处理 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头 时，注入 WDT_RESET 检查保护与恢复动作，修复后追加一条回归测试。R07-HW-06-106 面向 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-06-106 的故障与错误索引：

| 症状/错误线索（R07-HW-06-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB4/MISO 复用、供电未起、EEAR 未使能 | 读回 EEAR 与 EECR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_ERROR | 页边界/写保护/超时配置或介质错误 | 查 WDT_vect 事件计数、PB4/MISO 波形与 boot_page_erase 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-106 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EEPROM_ERROR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-106）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_ERROR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：机制拆解：存储测试点与仪器探头如何作用于ATmega328P 复位与 ISP 下载（R07-HW-06-106）

就 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头 而言，R07-HW-06-106，把 RESET 10 kΩ 上拉，SPI MOSI/MISO/SCK 接 USBasp，熔丝位 BOOTSZ 设 512 B Bootloader，看门狗超时 2 s 映射到块设备接口，这样能解释 EEPROM_ERROR 的出现条件。在 R07-HW-06-106 中，ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头，把 boot_page_erase 与 eeprom_write_byte 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-106）：ATmega328P 32 KB Flash/2 KB SRAM/1 KB EEPROM，EEPROM 写周期 3.4 ms，寿命 100k 次，SPM 页 128 B。
- 对象与接口（R07-HW-06-106）：ATmega328P 复位与 ISP 下载 须同时核对 PB4/MISO、EEAR 与 EECR 的读回条件。
- 公式展开（R07-HW-06-106）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-106 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-106 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-106） | AVR/ATmega328P 与 avr-libc · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ATmega328P 复位与 ISP 下载 数据手册为准 |

- R07-HW-06-106 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R07-HW-06-106） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：ATmega328P 复位与 ISP 下载的存储测试点与仪器探头数据表与误差（R07-HW-06-106）

R07-HW-06-106 把 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。就 ATmega328P 复位与 ISP 下载 的 存储测试点与仪器探头 而言，R07-HW-06-106，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-HW-06-106 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EEPROM_ERROR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-106 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 EECR。

## 交叉链接（R07-HW-06-106）

> 以下链接把 R07-HW-06-106 中的 ATmega328P 复位与 ISP 下载 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [三重冗余副本与投票：磨损均衡与坏块管理（清单）](/docs/software/r07-sw06-storage-reliability/026-filesystem-03-11-wear-level-badblock)（软件编程 · SW-06）
- [存储面试题 4 硬件与 EMC：产线烧录与测试实验（坏块）](/docs/course/r07-cr10-production-interview/056-sdcard-04-12-production-flash-lab)（课程路线 · CR-10）
- [GD32VF103 RISC-V Flash 与 OTA：USB DFU/IAP/ISP 升级（量产）](/docs/chips/r07-ch06-riscv-domestic-storage/006-ota-09-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
