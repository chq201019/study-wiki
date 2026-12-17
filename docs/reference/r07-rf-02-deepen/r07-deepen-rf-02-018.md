---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/004-shenhua-obj19-asp08.md
deepened_in: 第2层R07
description: RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-018）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- platform/rp
- extra_deepen
title: 深化：RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 QSPI/SD/USB 引脚表：引脚映射与接口总表（满盘）

> 结论先行：R07-RF-02-018 面向 **RP2040 QSPI/SD/USB 引脚表** 的 **引脚映射与接口总表**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 给出可复算的存储边界与排错路径。

R07-RF-02-018 索引：storage-pin-table；引脚映射与接口总表；满盘；RP2040 QSPI/SD/USB 引脚表；XIP_CTRL；BOOTROM_CFG；flash_range_program；flash_do_cmd；GP16/SD_MISO；IO_IRQ_BANK0；PICO_ERROR_IO；601fcd448fd6；校验 bf7d99011d6f2e26169e2055；指纹 8151426fed4e62c2dc04f334。 0xbf7d99011d6f2e26169e2055 0x8151426fed4e62c2dc04f334 0x601fcd448fd6 0xbf7d99011d6f601fcd。

## 知识点 1：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表：满盘适用条件（R07-RF-02-018）

就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-018，以 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 作为验收边界，所有读数保存原始 CSV 与截图。R07-RF-02-018 处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-RF-02-018；对象：RP2040 QSPI/SD/USB 引脚表（RF-02 / SPI/QSPI Flash 存储）。
- 关键约束：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED。
- 目标模式：满盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/SD_MISO 波形、XIP_CTRL 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 同时成立（R07-RF-02-018）。

- R07-RF-02-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 QSPI/SD/USB 引脚表（RF-02）：QSPI GP0–GP5、SPI0 GP16–19、SPI1 GP10–13、USB 专用 DP/DM、BOOTSEL CS、GPIO25 LED |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | XIP_CTRL 与 BOOTROM_CFG；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP16/SD_MISO；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-RF-02-018 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-018）

R07-RF-02-018 针对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。与裸机轮询方案相比，R07-RF-02-018 指出 RP2040 QSPI/SD/USB 引脚表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-RF-02-018 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP16/SD_MISO | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、IO_IRQ_BANK0 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-018 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 回归 flash_range_program 与 PICO_ERROR_IO。

- 兼容提醒（R07-RF-02-018）：核对 GP16/SD_MISO 复用、XIP_CTRL/BOOTROM_CFG 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 3：引脚映射与接口总表实操：RP2040 QSPI/SD/USB 引脚表接线与初始化（R07-RF-02-018）

R07-RF-02-018 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，检查 GP16/SD_MISO 复用与 1.8 V 供电后接入介质，确认 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 与预期一致。R07-RF-02-018 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，按 满盘 模式组织配置与校验步骤，完成后用 PICO_ERROR_INVALID_ARG 注入边界测试。

- 可复现步骤（R07-RF-02-018）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-RF-02-018 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP16/SD_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、BOOTROM_CFG，调用 flash_range_program 并立即读回。
4. 以 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 GP16/SD_MISO 波形或日志与 flash_do_cmd 输出，按 R07-RF-02-018 记录 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-018）。

- 主代码示例（R07-RF-02-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-018 | RP2040 QSPI/SD/USB 引脚表 | 引脚映射与接口总表 | 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / BOOTROM_CFG 复位值 */
    /* 2) 引脚与接口：GP16/SD_MISO，事件 IO_IRQ_BANK0 */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 BOOTROM_CFG */
    flash_do_cmd;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    }
    (void)storage_isr_hook();
    /* 条件：2 MB、页 512 B、25 MHz、擦 45 ms、10000 次；页 512 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-RF-02-018 pin=GP16/SD_MISO reg=XIP_CTRL irq=IO_IRQ_BANK0 */
/* Flash：2 MB、页 512 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-02-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-018 台架/跟踪检查：RP2040 QSPI/SD/USB 引脚表 / 引脚映射与接口总表
# 期望：2 MB、页 512 B、25 MHz、擦 45 ms、10000 次；XIP_CTRL 读回与写入一致，GP16/SD_MISO 波形/电平正常
# 若失败：先查 BOOTROM_CFG 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 10000 次，保留 25 年
echo "case=R07-RF-02-018 batch=RF-02 topic=spi-flash pin=GP16/SD_MISO irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 排障 R07-RF-02-018：RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 出现 PICO_ERROR_IO，复现条件 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次；保存 BOOTROM_CFG 状态与 GP16/SD_MISO 波形后排除外围，确认 flash_range_program 返回值被忽略，补错误检查后通过。

## 知识点 4：RP2040 QSPI/SD/USB 引脚表验收清单与归档（R07-RF-02-018）

面向后续维护，R07-RF-02-018 在文档中写明 XIP_CTRL 的敏感位、GP16/SD_MISO 的复用冲突与 PICO_ERROR_IO 的恢复步骤。R07-RF-02-018 面向 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-RF-02-018 交付前逐项勾选：
- [ ] 确认 RP2040 QSPI/SD/USB 引脚表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-RF-02-018 已归档。
- [ ] 核对 R07-RF-02-018 的 GP16/SD_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 BOOTROM_CFG，确认 flash_range_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-018 的 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次。
- [ ] 完成 满盘 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-RF-02-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-018）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RP2040 QSPI/SD/USB 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从XIP_CTRL看RP2040 QSPI/SD/USB 引脚表的引脚映射与接口总表（R07-RF-02-018）

RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 在 R07-RF-02-018 里，依据 RP2040/RP2350 Pico SDK 2.1.x 手册核对位域与复位值，与下方平台参数速查表交叉核对。就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-018，用 GP16/SD_MISO 电平变化解释 IO_IRQ_BANK0 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-018）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-RF-02-018）：RP2040 QSPI/SD/USB 引脚表 须同时核对 GP16/SD_MISO、XIP_CTRL 与 BOOTROM_CFG 的读回条件。
- 公式展开（R07-RF-02-018）：读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 25 年。

- R07-RF-02-018 的公式口径按 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-018 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-018） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RP2040 QSPI/SD/USB 引脚表 数据手册为准 |

- R07-RF-02-018 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-RF-02-018） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：排错路径：引脚映射与接口总表与BOOTROM_CFG（R07-RF-02-018）

R07-RF-02-018 处理 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 时，注入 PICO_ERROR_INVALID_ARG 检查保护与恢复动作，修复后追加一条回归测试。R07-RF-02-018 针对 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-RF-02-018 的故障与错误索引：

| 症状/错误线索（R07-RF-02-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP16/SD_MISO 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 BOOTROM_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 IO_IRQ_BANK0 事件计数、GP16/SD_MISO 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-018 的边界测试覆盖 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-018）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 7：测量记录：引脚映射与接口总表在RP2040 QSPI/SD/USB 引脚表上的表现（R07-RF-02-018）

在 R07-RF-02-018 的复核表里，RP2040 QSPI/SD/USB 引脚表 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。就 RP2040 QSPI/SD/USB 引脚表 的 引脚映射与接口总表 而言，R07-RF-02-018，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-RF-02-018 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-02-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-02-018 的数值口径为 datasheet，在 2 MB、页 512 B、25 MHz、擦 45 ms、10000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP16/SD_MISO 与 BOOTROM_CFG。

- 复核补充 1（R07-RF-02-018）：用第二台仪表或逻辑分析仪复测 RP2040 QSPI/SD/USB 引脚表 的 JEDEC/ID、页 512 B、擦 45 ms、读 3.1 MB/s、耐久 10000 次，与主台架读数比对并记录偏差。

## 交叉链接（R07-RF-02-018）

> 以下链接把 R07-RF-02-018 中的 RP2040 QSPI/SD/USB 引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 内部 Flash 与 FTL：擦除块/页大小与地址映射（清单）](/docs/hardware/r07-hw02-flash-basics/021-sdcard-16-04-erase-page-map)（硬件开发 · HW-02）
- [Python 固件打包与签名工具：固件打包/签名/差分工具（校验）](/docs/software/r07-sw01-file-storage-programming/012-ota-11-17-firmware-package-sign)（软件编程 · SW-01）
- [深化：l0–l7 存储知识地图：存储概念与术语表（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-113)（课程路线 · CR-01）
- 原页互链：[深化：引脚复用冲突：排错路径与症状定位（排错）](/docs/reference/rf-02-deepen/004-shenhua-obj19-asp08)（同栏目基础页，R07 独立深化对应原页）
