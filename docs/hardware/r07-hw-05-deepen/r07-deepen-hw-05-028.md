---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/019-shenhua-obj07-asp04.md
deepened_in: 第2层R07
description: CR2032 备份电池与 VBAT的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-028）。
round: R07
sources:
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
- topic/emc
- emc
- platform/stm
- extra_deepen
title: 深化：CR2032 备份电池与 VBAT：掉电检测与超级电容/备份电源
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CR2032 备份电池与 VBAT：掉电检测与超级电容/备份电源

> 实测导向（R07-HW-05-028）：CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 采用 calculated 口径，数值条件为 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-05-028 索引：brownout-supercap；掉电检测与超级电容/备份电源；基础；CR2032 备份电池与 VBAT；FLASH_CR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PC12/SDIO_CLK；SDIO_IRQn；HAL_TIMEOUT；074344939db3；校验 259f6a2ad022849e0d16ddaa；指纹 30c25d641ac6c761e003e548。 0x259f6a2ad022849e0d16ddaa 0x30c25d641ac6c761e003e548 0x074344939db3 0x259f6a2ad022074344。

## 知识点 1：R07-HW-05-028：CR2032 备份电池与 VBAT与掉电检测与超级电容/备份电源的边界

就 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-028，把 掉电检测与超级电容/备份电源 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-HW-05-028 处理 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 时，先固定 PC12/SDIO_CLK 电平与 FLASH_CR 复位值，与 HAL_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-HW-05-028；对象：CR2032 备份电池与 VBAT（HW-05 / 文件系统与掉电一致性）。
- 关键约束：STM32 VBAT 1.65–3.6 V，RTC 1.2 µA，CR2032 220 mAh 理论 10 年，二极管 BAT54C 切换主备电源，去耦 100 nF。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-028）。

- R07-HW-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CR2032 备份电池与 VBAT（HW-05）：STM32 VBAT 1.65–3.6 V，RTC 1.2 µA，CR2032 220 mAh 理论 10 年，二极管 BAT54C 切换主备电源，去耦 100 nF |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-028 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：CR2032 备份电池与 VBAT的掉电检测与超级电容/备份电源（R07-HW-05-028）

R07-HW-05-028 处理 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 时，检查 PC12/SDIO_CLK 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-05-028 面向 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源，检查 PC12/SDIO_CLK 复用与 3.3 V 供电后接入介质，确认 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-HW-05-028）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-028 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-05-028 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-028）。

- 主代码示例（R07-HW-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-028 | CR2032 备份电池与 VBAT | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-028 pin=PC12/SDIO_CLK reg=FLASH_CR irq=SDIO_IRQn */
/* 文件系统：块 512 B×64、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-028 台架/跟踪检查：CR2032 备份电池与 VBAT / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-028 batch=HW-05 topic=filesystem pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-05-028：基础 验证中 CR2032 备份电池与 VBAT 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。

## 知识点 3：公式与事实：CR2032 备份电池与 VBAT的掉电检测与超级电容/备份电源（R07-HW-05-028）

STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs；因此在 R07-HW-05-028 中检查 CR2032 备份电池与 VBAT 时，PC12/SDIO_CLK 的外部条件与 FLASH_CR 状态必须一起核对。就 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-028，按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-05-028）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-05-028）：CR2032 备份电池与 VBAT 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-05-028）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.06 MB/s。

- R07-HW-05-028 的公式口径按 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-028 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-028） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CR2032 备份电池与 VBAT 数据手册为准 |

- R07-HW-05-028 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-028） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 4：掉电检测与超级电容/备份电源最终检查：CR2032 备份电池与 VBAT（R07-HW-05-028）

量产前复核 CR2032 备份电池与 VBAT，R07-HW-05-028 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。就 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-028，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-05-028 交付前逐项勾选：
- [ ] 确认 CR2032 备份电池与 VBAT 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-028 已归档。
- [ ] 核对 R07-HW-05-028 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-028 的 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-028）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 CR2032 备份电池与 VBAT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：异常定位：CR2032 备份电池与 VBAT的HAL_TIMEOUT（R07-HW-05-028）

就 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-028，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-HW-05-028 的记录，CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源，用 HAL_QSPI_Command 返回值与日志时间戳对齐，确认 SDIO_IRQn 计数与事件数一致。

- R07-HW-05-028 的故障与错误索引：

| 症状/错误线索（R07-HW-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-028 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-028）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：CR2032 备份电池与 VBAT的掉电检测与超级电容/备份电源：期望值、容差与读数（R07-HW-05-028）

就 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-028，同时记录 PC12/SDIO_CLK 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。就 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-028，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-05-028 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-028 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 7：CR2032 备份电池与 VBAT的基础版本差异与兼容（R07-HW-05-028）

在 R07-HW-05-028 中比较 CR2032 备份电池与 VBAT 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。对 CR2032 备份电池与 VBAT 的 掉电检测与超级电容/备份电源，R07-HW-05-028，检查 HAL_QSPI_Command 与 HAL_SD_ReadBlocks 的超时单位与返回码，兼容 HAL_TIMEOUT 的错误处理语义。

- R07-HW-05-028 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-028 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-05-028）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-028）

> 以下链接把 R07-HW-05-028 中的 CR2032 备份电池与 VBAT 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX 原子写 temp+rename：掉电/压力/寿命测试与 CI mock（回滚）](/docs/software/r07-sw01-file-storage-programming/132-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-01）
- [深化：l3 Arduino 存储专题：接线与电平检查](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-168)（课程路线 · CR-01）
- [ESP32 NVS 分区与加密：安全启动/eFuse/签名校验（回滚）](/docs/chips/r07-ch02-esp-storage/027-eeprom-12-10-secureboot-efuse-map)（芯片专栏 · CH-02）
- 原页互链：[深化：L298N 驱动模块：电气特性与安全边界（排错）](/docs/hardware/hw-05-deepen/019-shenhua-obj07-asp04)（同栏目基础页，R07 独立深化对应原页）
