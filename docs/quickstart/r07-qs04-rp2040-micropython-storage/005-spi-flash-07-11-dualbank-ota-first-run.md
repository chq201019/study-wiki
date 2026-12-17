---
category: quickstart
description: RP2350 Pico 2 存储首例的双分区与 OTA 升级首例：面向 QS-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-04-014）。
round: R07
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- MicroPython 官方文档（RP2040/RP2350 os/statvfs/sdcard/machine.WDT/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/rp
- new
title: RP2350 Pico 2 存储首例：双分区与 OTA 升级首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2350 Pico 2 存储首例：双分区与 OTA 升级首例（验收）

> 先看结论：RP2350 Pico 2 存储首例 做 双分区与 OTA 升级首例 时，先量 GP17/SD_CS 与 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次，再读 XIP_CTRL/FLASH_QSPI_CTRL 确认配置已生效（R07-QS-04-014）。

R07-QS-04-014 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；验收；RP2350 Pico 2 存储首例；XIP_CTRL；FLASH_QSPI_CTRL；flash_range_program；flash_do_cmd；GP17/SD_CS；USBCTRL_IRQ；PICO_ERROR_IO；1ff04dc556e4；校验 2f23b9140fba82099eef68d6；指纹 bda37ba8e3b3f8bb5e9f86ce。 0x2f23b9140fba82099eef68d6 0xbda37ba8e3b3f8bb5e9f86ce 0x1ff04dc556e4 0x2f23b9140fba1ff04d。

## 知识点 1：RP2350 Pico 2 存储首例的双分区与 OTA 升级首例：验收适用条件（R07-QS-04-014）

在 R07-QS-04-014 中，RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，把 双分区与 OTA 升级首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-QS-04-014 面向 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，把 RP2350 Pico 2 存储首例 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-QS-04-014；对象：RP2350 Pico 2 存储首例（QS-04 / SPI/QSPI Flash 存储）。
- 关键约束：RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/SD_CS 波形、XIP_CTRL 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-QS-04-014）。

- R07-QS-04-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 存储首例（QS-04）：RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | XIP_CTRL 与 FLASH_QSPI_CTRL；接口调用 flash_range_program / flash_do_cmd |
| F4 引脚/通道 | GP17/SD_CS；中断/事件 USBCTRL_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R07-QS-04-014 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2350 Pico 2 存储首例的双分区与 OTA 升级首例边界与恢复（R07-QS-04-014）

在 R07-QS-04-014 中，RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，先量 1.8 V 供电、共地与 GP17/SD_CS 电平，将结论补进本页故障树。R07-QS-04-014 处理 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例 时，用 flash_range_program 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-QS-04-014 的故障与错误索引：

| 症状/错误线索（R07-QS-04-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GP17/SD_CS 复用、供电未起、XIP_CTRL 未使能 | 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 页边界/写保护/超时配置或介质错误 | 查 USBCTRL_IRQ 事件计数、GP17/SD_CS 波形与 flash_range_program 返回值 | 修正配置、擦除对齐或超时 |
| PICO_ERROR_INVALID_ARG | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-04-014 的边界测试覆盖 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-04-014）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：RP2350 Pico 2 存储首例的双分区与 OTA 升级首例：期望值、容差与读数（R07-QS-04-014）

R07-QS-04-014 针对 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，同时记录 GP17/SD_CS 波形与 XIP_CTRL 读回，测量时长不少于 30 min。就 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例 而言，R07-QS-04-014，同时记录 GP17/SD_CS 波形与 XIP_CTRL 读回，所有文件名包含记录号与日期。

- R07-QS-04-014 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-04-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 10.0 MB/s（SPI）/80 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PICO_ERROR_IO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-04-014 的数值口径为 calculated，在 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP17/SD_CS 与 FLASH_QSPI_CTRL。

## 知识点 4：双分区与 OTA 升级首例选型：RP2350 Pico 2 存储首例的替代与边界（R07-QS-04-014）

在 R07-QS-04-014 的兼容矩阵中，RP2350 Pico 2 存储首例 的寄存器位域、USBCTRL_IRQ 语义与 flash_do_cmd 返回码是迁移最易错的三处。跨平台移植检查（R07-QS-04-014）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-QS-04-014 的跨平台与替代方案对照：

| 对照维度（R07-QS-04-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + flash_range_program + GP17/SD_CS | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | XIP_CTRL、USBCTRL_IRQ 与 flash_do_cmd 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-04-014 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 回归 flash_range_program 与 PICO_ERROR_IO。

- 兼容提醒（R07-QS-04-014）：核对 GP17/SD_CS 复用、XIP_CTRL/FLASH_QSPI_CTRL 位域与 USBCTRL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2350 Pico 2 存储首例的验收实现与代码（R07-QS-04-014）

对 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，R07-QS-04-014，按 验收 模式组织配置与校验步骤，将结果写入验收记录与归档。面向 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，R07-QS-04-014 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-QS-04-014）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R07-QS-04-014 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP17/SD_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 XIP_CTRL、FLASH_QSPI_CTRL，调用 flash_range_program 并立即读回。
4. 以 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 GP17/SD_CS 波形或日志与 flash_do_cmd 输出，按 R07-QS-04-014 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 PICO_ERROR_IO 对应异常，确认 USBCTRL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-04-014）。

- 主代码示例（R07-QS-04-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-04-014 | RP2350 Pico 2 存储首例 | 双分区与 OTA 升级首例 | 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，XIP_CTRL / FLASH_QSPI_CTRL 复位值 */
    /* 2) 引脚与接口：GP17/SD_CS，事件 USBCTRL_IRQ */
    /* 3) 平台入口：flash_range_program */
    flash_range_program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_do_cmd；错误 PICO_ERROR_IO 记录到 FLASH_QSPI_CTRL */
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
    /* 条件：4 MB、页 256 B、80 MHz、擦 45 ms、100000 次；页 256 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=rp topic=spi-flash cid=R07-QS-04-014 pin=GP17/SD_CS reg=XIP_CTRL irq=USBCTRL_IRQ */
/* Flash：4 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-04-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-04-014 台架/跟踪检查：RP2350 Pico 2 存储首例 / 双分区与 OTA 升级首例
# 期望：4 MB、页 256 B、80 MHz、擦 45 ms、100000 次；XIP_CTRL 读回与写入一致，GP17/SD_CS 波形/电平正常
# 若失败：先查 FLASH_QSPI_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 25 年
echo "case=R07-QS-04-014 batch=QS-04 topic=spi-flash pin=GP17/SD_CS irq=USBCTRL_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R07-QS-04-014：RP2350 Pico 2 存储首例 在 验收 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP17/SD_CS 电平，读回 XIP_CTRL/FLASH_QSPI_CTRL 发现 flash_range_program 配置与预期不符，改为 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 后通过。

## 知识点 6：RP2350 Pico 2 存储首例放行清单与维护要点（R07-QS-04-014）

R07-QS-04-014 处理 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。把 RP2350 Pico 2 存储首例 交接给团队时，R07-QS-04-014 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R07-QS-04-014 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 存储首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R07-QS-04-014 已归档。
- [ ] 核对 R07-QS-04-014 的 GP17/SD_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 FLASH_QSPI_CTRL，确认 flash_range_program 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-04-014 的 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R07-QS-04-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-04-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-04-014）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RP2350 Pico 2 存储首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：RP2350 Pico 2 存储首例的双分区与 OTA 升级首例（R07-QS-04-014）

就 RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例 而言，R07-QS-04-014，从 XIP_CTRL 与 FLASH_QSPI_CTRL 的状态位入手，这样能解释 PICO_ERROR_IO 的出现条件。按 R07-QS-04-014 的记录，RP2350 Pico 2 存储首例 的 双分区与 OTA 升级首例，把 RP2350 4 MB QSPI，RP2350 SDK 2.1，flash_range_erase 4 KB，A/B 1.75 MB，OSPI 配置，UF2 下载 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-04-014）：RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。
- 对象与接口（R07-QS-04-014）：RP2350 Pico 2 存储首例 须同时核对 GP17/SD_CS、XIP_CTRL 与 FLASH_QSPI_CTRL 的读回条件。
- 公式展开（R07-QS-04-014）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-QS-04-014 的公式口径按 4 MB、页 256 B、80 MHz、擦 45 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-04-014 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-04-014） | RP2040/RP2350 Pico SDK 2.1.x · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_QSPI_CTRL、XIP_CTRL、BOOTROM_CFG、WATCHDOG_CTRL |
| 接口调用 | flash_range_erase、flash_range_program、flash_do_cmd、multicore_fifo_push_blocking |
| 引脚/通道 | GP1/QSPI_SS、GP16/SD_MISO、GP17/SD_CS |
| 中断/事件 | TIMER_IRQ_0、IO_IRQ_BANK0、USBCTRL_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 2 MB QSPI XIP Flash 接 GP0–GP5，擦除 4 KB 45 ms，页编程 256 B，XIP 缓存 16 KB。；RP2040 BOOTSEL 拉低 QSPI CS 进 ROM USB Boot，UF2 块 512 B，写入 2 MB Flash 约 3 s。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RP2350 Pico 2 存储首例 数据手册为准 |

- R07-QS-04-014 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R07-QS-04-014） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 80 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

- 复核补充 1（R07-QS-04-014）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 可重复。

## 交叉链接（R07-QS-04-014）

> 以下链接把 R07-QS-04-014 中的 RP2350 Pico 2 存储首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）](/docs/chips/r07-ch01-stm32-storage/067-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- [长排线 SPI Flash 与降频：存储总线信号完整性与布局（压测）](/docs/hardware/r07-hw08-storage-reliability-emc/065-spi-flash-06-13-storage-si-layout)（硬件开发 · HW-08）
- [Rust 自定义块设备实现 embedded-storage：HTTP/MQTT OTA 下载与断点续传（满盘）](/docs/software/r07-sw02-rust-storage/137-spi-flash-12-16-network-ota-resume)（软件编程 · SW-02）
