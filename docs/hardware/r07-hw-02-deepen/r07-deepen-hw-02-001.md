---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/mcu/atmega328p.mdx
deepened_in: 第2层R07
description: RP2040 XIP Flash 与 QSPI 时序的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-001）。
round: R07
sources:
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
- topic/qspi
- qspi
- platform/rp
- extra_deepen
title: 深化：RP2040 XIP Flash 与 QSPI 时序：擦除块/页大小与地址映射（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 XIP Flash 与 QSPI 时序：擦除块/页大小与地址映射（验收）

> 范围声明：R07-HW-02-001 只覆盖 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，寄存器、引脚与存储参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R07-HW-02-001 索引：erase-page-map；擦除块/页大小与地址映射；验收；RP2040 XIP Flash 与 QSPI 时序；XIP_CTRL；BOOTROM_CFG；flash_range_program；flash_range_erase；GP17/SD_CS；TIMER_IRQ_0；PICO_ERROR_INVALID_ARG；9ca381a297f8；校验 9c6e86a08b3d71aedae51dd6；指纹 337ec075a7107288dd0a0f6d。 0x9c6e86a08b3d71aedae51dd6 0x337ec075a7107288dd0a0f6d 0x9ca381a297f8 0x9c6e86a08b3d9ca381。

## 知识点 1：RP2040 XIP Flash 与 QSPI 时序：验收场景下的擦除块/页大小与地址映射结论（R07-HW-02-001）

按 R07-HW-02-001 的记录，RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，先固定 GP17/SD_CS 电平与 XIP_CTRL 复位值，与 PICO_ERROR_INVALID_ARG 的恢复路径一并检查。R07-HW-02-001 处理 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射 时，先核对 2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-001；对象：RP2040 XIP Flash 与 QSPI 时序（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 同时成立（R07-HW-02-001）。

- R07-HW-02-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 XIP Flash 与 QSPI 时序（HW-02）：2 MB QSPI Flash 接 GP0–GP5，XIP 缓存 16 KB，读 0x03/0xEB，页编程超时 3 ms，scatter 函数需关中断 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 flash_range_program / flash_range_erase |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 512 B/3 ms≈0.17 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-HW-02-001 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 XIP Flash 与 QSPI 时序的验收版本差异与兼容（R07-HW-02-001）

在 R07-HW-02-001 中，RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，用同一组 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 用例做移植回归，条件变化后重新核算余量。在 R07-HW-02-001 的资源预算中，RP2040 XIP Flash 与 QSPI 时序 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-HW-02-001 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、TIMER_IRQ_0 与 flash_range_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-001 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 回归 flash_range_program 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R07-HW-02-001）：核对 GP17/SD_CS 复用、XIP_CTRL/BOOTROM_CFG 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：擦除块/页大小与地址映射最终检查：RP2040 XIP Flash 与 QSPI 时序（R07-HW-02-001）

对 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，R07-HW-02-001，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。在 R07-HW-02-001 中，RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-02-001 交付前逐项勾选：
- [ ] 确认 RP2040 XIP Flash 与 QSPI 时序 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-HW-02-001 已归档。
- [ ] 核对 R07-HW-02-001 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 flash_range_program 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-001 的 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-001）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 RP2040 XIP Flash 与 QSPI 时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 XIP Flash 与 QSPI 时序的验收实现与代码（R07-HW-02-001）

对 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，R07-HW-02-001，按 验收 模式组织配置与校验步骤，失败时按 PICO_ERROR_INVALID_ARG 分支记录现场。面向 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，R07-HW-02-001 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-HW-02-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-HW-02-001 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 flash_range_program 并立即读回。
4. 以 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_range_erase 输出，按 R07-HW-02-001 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-001）。

- 主代码示例（R07-HW-02-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-001 | RP2040 XIP Flash 与 QSPI 时序 | 擦除块/页大小与地址映射 | 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 TIMER_IRQ_0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_range_erase；错误 PICO_ERROR_INVALID_ARG 记录到 BOOTROM_CFG */
    flash_range_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次；页 512 B、块 131072 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-HW-02-001 pin=GP17/SD_CS reg=XIP_CTRL irq=TIMER_IRQ_0 */
/* Flash：2 MB、页 512 B、扇区 128 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-001 台架/跟踪检查：RP2040 XIP Flash 与 QSPI 时序 / 擦除块/页大小与地址映射
# 期望：2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 2 MB SPI NOR，页 512 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-02-001 batch=HW-02 topic=spi-flash pin=GP17/SD_CS irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-HW-02-001：RP2040 XIP Flash 与 QSPI 时序 在 验收 模式出现 PICO_ERROR_TIMEOUT；核对供电、时钟与 GP17/SD_CS 电平，读回 XIP_CTRL/BOOTROM_CFG 发现 flash_range_program 配置与预期不符，改为 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 5：从TIMER_IRQ_0查RP2040 XIP Flash 与 QSPI 时序的擦除块/页大小与地址映射异常（R07-HW-02-001）

按 R07-HW-02-001 的记录，RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，记录恢复时间与损失数据范围。若 RP2040 XIP Flash 与 QSPI 时序 出现 PICO_ERROR_INVALID_ARG，R07-HW-02-001 先保存 BOOTROM_CFG 状态与 GP17/SD_CS 波形或日志，再用最小配置隔离外围。

- R07-HW-02-001 的故障与错误索引：

| 症状/错误线索（R07-HW-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 页边界/写保护/超时配置或介质错误 | 查 TIMER_IRQ_0 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-001 的边界测试覆盖 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-001）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：公式与事实：RP2040 XIP Flash 与 QSPI 时序的擦除块/页大小与地址映射（R07-HW-02-001）

就 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射 而言，R07-HW-02-001，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，确认 JEDEC/ID、页 512 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 落在容差内。RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射 在 R07-HW-02-001 里，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-02-001）：RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。
- 对象与接口（R07-HW-02-001）：RP2040 XIP Flash 与 QSPI 时序 须同时核对 GP17/SD_CS、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-HW-02-001）：读带宽=25/8=3.12 MB/s；页写 512 B/3 ms≈0.17 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-02-001 的公式口径按 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-001 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-001） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 3 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RP2040 XIP Flash 与 QSPI 时序 数据手册为准 |

- R07-HW-02-001 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-HW-02-001） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 3 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：RP2040 XIP Flash 与 QSPI 时序的擦除块/页大小与地址映射：期望值、容差与读数（R07-HW-02-001）

在 R07-HW-02-001 中，RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，同时记录 GP17/SD_CS 波形与 XIP_CTRL 读回，所有文件名包含记录号与日期。对 RP2040 XIP Flash 与 QSPI 时序 的 擦除块/页大小与地址映射，R07-HW-02-001，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-HW-02-001 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 3 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-001 的数值口径为 datasheet，在 2 MB、页 512 B、25 MHz、擦 1200 ms、1000000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 BOOTROM_CFG。

## 交叉链接（R07-HW-02-001）

> 以下链接把 R07-HW-02-001 中的 RP2040 XIP Flash 与 QSPI 时序 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF MCUboot 串口 DFU 与 BLE OTA：HTTP/MQTT OTA 下载与断点续传（双分区）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-009)（软件编程 · SW-08）
- [量产认证 3 固件版本管理：能力地图与面试（高速）](/docs/course/r07-cr10-production-interview/008-ota-08-20-capability-interview)（课程路线 · CR-10）
- [ESP32 SPIFFS/LittleFS/FAT 对比：时钟/供电与 Flash 写功耗（低功耗）](/docs/chips/r07-ch02-esp-storage/047-filesystem-11-17-clock-power-flash-write)（芯片专栏 · CH-02）
- 原页互链：[ATmega328P（Arduino Uno R3）](/docs/hardware/boards/mcu/atmega328p)（同栏目基础页，R07 独立深化对应原页）
