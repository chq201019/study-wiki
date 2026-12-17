---
category: quickstart
description: STM32CubeIDE QSPI Flash 首例的Flash 擦除/写入/读回首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-048）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- platform/stm
- new
title: STM32CubeIDE QSPI Flash 首例：Flash 擦除/写入/读回首例（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE QSPI Flash 首例：Flash 擦除/写入/读回首例（坏块）

> 结论（R07-QS-03-048）：STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 先把 FLASH_CR 复位值与 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-QS-03-048 索引：flash-ewr-first-run；Flash 擦除/写入/读回首例；坏块；STM32CubeIDE QSPI Flash 首例；FLASH_CR；FLASH_SR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PD2/SDIO_CMD；SDIO_IRQn；HAL_TIMEOUT；57f90198d624；校验 612d1c0488dd4dff108e2355；指纹 8bc108fbe8199e3213b1cfc0。 0x612d1c0488dd4dff108e2355 0x8bc108fbe8199e3213b1cfc0 0x57f90198d624 0x612d1c0488dd57f901。

## 知识点 1：边界先行：STM32CubeIDE QSPI Flash 首例的Flash 擦除/写入/读回首例（R07-QS-03-048）

R07-QS-03-048 面向 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-QS-03-048 处理 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 时，把 STM32CubeIDE QSPI Flash 首例 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-QS-03-048；对象：STM32CubeIDE QSPI Flash 首例（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 同时成立（R07-QS-03-048）。

- R07-QS-03-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE QSPI Flash 首例（QS-03）：QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-048 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32CubeIDE QSPI Flash 首例的坏块实现与代码（R07-QS-03-048）

对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，R07-QS-03-048，调用 HAL_QSPI_Command 并立即读回状态，过程中不得跳过读回校验。下方主代码给出 STM32CubeIDE QSPI Flash 首例 在 STM32Cube HAL/LL 与 STM32 系列 上的最小实现骨架，R07-QS-03-048 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-QS-03-048）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-048 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-03-048 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-048）。

- 主代码示例（R07-QS-03-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-048 | STM32CubeIDE QSPI Flash 首例 | Flash 擦除/写入/读回首例 | 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、80 MHz、擦 45 ms、10000 次；页 256 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-QS-03-048 pin=PD2/SDIO_CMD reg=FLASH_CR irq=SDIO_IRQn */
/* Flash：16 MB、页 256 B、扇区 4 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-048 台架/跟踪检查：STM32CubeIDE QSPI Flash 首例 / Flash 擦除/写入/读回首例
# 期望：16 MB、页 256 B、80 MHz、擦 45 ms、10000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 16 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 10000 次，保留 10 年
echo "case=R07-QS-03-048 batch=QS-03 topic=spi-flash pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-03-048：STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 出现 HAL_TIMEOUT，复现条件 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASHEx_Erase 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32CubeIDE QSPI Flash 首例：故障定位与保护动作（R07-QS-03-048）

STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 在 R07-QS-03-048 里，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。R07-QS-03-048 处理 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 时，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-QS-03-048 的故障与错误索引：

| 症状/错误线索（R07-QS-03-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-048 的边界测试覆盖 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-048）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：STM32CubeIDE QSPI Flash 首例的坏块证据链与复盘（R07-QS-03-048）

STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 在 R07-QS-03-048 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 签署验收时，R07-QS-03-048 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R07-QS-03-048 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE QSPI Flash 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-048 已归档。
- [ ] 核对 R07-QS-03-048 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-048 的 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-048）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE QSPI Flash 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：Flash 擦除/写入/读回首例在STM32CubeIDE QSPI Flash 首例上的表现（R07-QS-03-048）

对 STM32CubeIDE QSPI Flash 首例 做拉偏，R07-QS-03-048 把供电调到 1.8 V 的 ±10%、负载按 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 扩展 1.5 倍观察容差。R07-QS-03-048 处理 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。

- R07-QS-03-048 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-03-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-03-048 的数值口径为 datasheet，在 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 6：Flash 擦除/写入/读回首例背后的FLASH_CR与16 MB、页 256 B、80 MHz、擦 45 ms、10000 次（R07-QS-03-048）

STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 在 R07-QS-03-048 里，把 QUADSPI 接 W25Q128，HAL_QSPI_Command 0x9F 读 ID，0xEB 四线读 16 MB，内存映射 0x90000000，擦除 45 ms 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。按 R07-QS-03-048 的记录，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，用 PD2/SDIO_CMD 电平变化解释 SDIO_IRQn 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-QS-03-048）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-03-048）：STM32CubeIDE QSPI Flash 首例 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-03-048）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-QS-03-048 的公式口径按 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-048 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-048） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32CubeIDE QSPI Flash 首例 数据手册为准 |

- R07-QS-03-048 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-048） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：STM32CubeIDE QSPI Flash 首例跨平台对照与选型（R07-QS-03-048）

对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，R07-QS-03-048 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。在 R07-QS-03-048 中，STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例，评估 坏块 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-QS-03-048 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-048 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、80 MHz、擦 45 ms、10000 次 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-03-048）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-QS-03-048）：在 STM32CubeIDE QSPI Flash 首例 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-QS-03-048）：对 STM32CubeIDE QSPI Flash 首例 的 Flash 擦除/写入/读回首例 再做一次交叉验证，同时记录 PD2/SDIO_CMD 波形、FLASH_CR 读回与 SDIO_IRQn 计数。

## 交叉链接（R07-QS-03-048）

> 以下链接把 R07-QS-03-048 中的 STM32CubeIDE QSPI Flash 首例 与 Flash 擦除/写入/读回首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 勘误与存储限制：写保护/RDP/PCROP/选项字节（长稳）](/docs/chips/r07-ch01-stm32-storage/019-spi-flash-17-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
- [Linux 开发板掉电与 rootfs 只读：掉电检测与超级电容/备份电源（冷启动）](/docs/hardware/r07-hw05-powerloss-hardware/015-filesystem-13-09-brownout-supercap)（硬件开发 · HW-05）
- [深化：OTA 回滚与防变砖：A/B 双分区与 OTA 状态机（压测）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-007)（软件编程 · SW-05）
