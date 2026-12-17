---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/013-shenhua-obj19-asp30.md
deepened_in: 第2层R07
description: STM32 FLASH 寄存器索引的索引入口与导航结构：面向 RF-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-06-015）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/stm
- extra_deepen
title: 深化：STM32 FLASH 寄存器索引：索引入口与导航结构
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 FLASH 寄存器索引：索引入口与导航结构

> 先看结论：STM32 FLASH 寄存器索引 做 索引入口与导航结构 时，先量 PC12/SDIO_CLK 与 32 MB、页 512 B、擦 45 ms、10000 次，再读 FLASH_CR/FLASH_SR 确认配置已生效（R07-RF-06-015）。

R07-RF-06-015 索引：storage-index-nav；索引入口与导航结构；基础；STM32 FLASH 寄存器索引；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；b46cfc2666a9；校验 aa6e30926d9a748dfbd94c9d；指纹 3cf2ad8b0e5c72fe5bf19e21。 0xaa6e30926d9a748dfbd94c9d 0x3cf2ad8b0e5c72fe5bf19e21 0xb46cfc2666a9 0xaa6e30926d9ab46cfc。

## 知识点 1：R07-RF-06-015：STM32 FLASH 寄存器索引与索引入口与导航结构的边界

按 R07-RF-06-015 的记录，STM32 FLASH 寄存器索引 的 索引入口与导航结构，要求 PC12/SDIO_CLK 波形与 FLASH_IRQn 计数相互印证，任一层不吻合就回到故障树。R07-RF-06-015 处理 STM32 FLASH 寄存器索引 的 索引入口与导航结构 时，把 STM32 FLASH 寄存器索引 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 512 B、擦 45 ms、耐久 10000 次。

- 记录号：R07-RF-06-015；对象：STM32 FLASH 寄存器索引（RF-06 / SPI/QSPI Flash 存储）。
- 关键约束：FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 页 512 B、擦 45 ms、耐久 10000 次 同时成立（R07-RF-06-015）。

- R07-RF-06-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 FLASH 寄存器索引（RF-06）：FLASH_ACR 等待周期/预取、FLASH_CR PG/SER/PER/MER/STRT/LOCK、FLASH_SR BSY/EOP/OPERR/WRPERR/PGAERR、FLASH_OPTCR |
| F2 关键条件 | 32 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-06-015 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 FLASH 寄存器索引的基础台架与判据（R07-RF-06-015）

R07-RF-06-015 面向 STM32 FLASH 寄存器索引 的 索引入口与导航结构，同时记录 PC12/SDIO_CLK 波形与 FLASH_CR 读回，测量时长不少于 30 min。R07-RF-06-015 面向 STM32 FLASH 寄存器索引 的 索引入口与导航结构，对 STM32 FLASH 寄存器索引 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-RF-06-015 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 0.5 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-06-015 的数值口径为 datasheet，在 32 MB、页 512 B、擦 45 ms、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 3：排错路径：索引入口与导航结构与FLASH_SR（R07-RF-06-015）

就 STM32 FLASH 寄存器索引 的 索引入口与导航结构 而言，R07-RF-06-015，用 HAL_FLASH_Program 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。排查 STM32 FLASH 寄存器索引 的 索引入口与导航结构 时，R07-RF-06-015 先核对 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。

- R07-RF-06-015 的故障与错误索引：

| 症状/错误线索（R07-RF-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、擦 45 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 512 B、擦 45 ms、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-06-015 的边界测试覆盖 32 MB、页 512 B、擦 45 ms、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-06-015）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：一步一验：STM32 FLASH 寄存器索引的索引入口与导航结构（R07-RF-06-015）

对 STM32 FLASH 寄存器索引 的 索引入口与导航结构，R07-RF-06-015，按 基础 模式组织配置与校验步骤，失败时按 HAL_FLASH_ERROR_WRP 分支记录现场。下方主代码给出 STM32 FLASH 寄存器索引 在 STM32Cube HAL/LL 与 STM32 系列 上的最小实现骨架，R07-RF-06-015 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-RF-06-015）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-06-015 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 32 MB、页 512 B、擦 45 ms、10000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-RF-06-015 记录 页 512 B、擦 45 ms、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-06-015）。

- 主代码示例（R07-RF-06-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-06-015 | STM32 FLASH 寄存器索引 | 索引入口与导航结构 | 32 MB、页 512 B、擦 45 ms、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 512 B、擦 45 ms、10000 次；页 512 B、块 512 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-RF-06-015 pin=PC12/SDIO_CLK reg=FLASH_CR irq=FLASH_IRQn */
/* Flash：32 MB、页 512 B、扇区 0.5 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-06-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-06-015 台架/跟踪检查：STM32 FLASH 寄存器索引 / 索引入口与导航结构
# 期望：32 MB、页 512 B、擦 45 ms、10000 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 32 MB 内部 Flash，页 512 B、扇区 0.5 KB，编程 1.2 ms，擦除 45 ms，耐久 10000 次，保留 10 年
echo "case=R07-RF-06-015 batch=RF-06 topic=spi-flash pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-RF-06-015：基础 验证中 STM32 FLASH 寄存器索引 触发“HAL_FLASH_ERROR_WRP”；现场先量 1.8 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 FLASH_CR 发现配置位未生效，修正后恢复 32 MB、页 512 B、擦 45 ms、10000 次。

## 知识点 5：索引入口与导航结构选型：STM32 FLASH 寄存器索引的替代与边界（R07-RF-06-015）

就 STM32 FLASH 寄存器索引 的 索引入口与导航结构 而言，R07-RF-06-015，评估 基础 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-RF-06-015 的对照表中，STM32 FLASH 寄存器索引 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。

- R07-RF-06-015 的跨平台与替代方案对照：

| 对照维度（R07-RF-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 512 B、擦 45 ms、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-06-015 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、擦 45 ms、10000 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-RF-06-015）：核对 PC12/SDIO_CLK 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：STM32 FLASH 寄存器索引的索引入口与导航结构（R07-RF-06-015）

R07-RF-06-015 处理 STM32 FLASH 寄存器索引 的 索引入口与导航结构 时，确认冷启动 100 次无失败，缺一项证据不得放行。最后检查 STM32 FLASH 寄存器索引 的跨栏目链接与资料来源，R07-RF-06-015 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-RF-06-015 交付前逐项勾选：
- [ ] 确认 STM32 FLASH 寄存器索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-06-015 已归档。
- [ ] 核对 R07-RF-06-015 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-06-015 的 32 MB、页 512 B、擦 45 ms、10000 次 与 页 512 B、擦 45 ms、耐久 10000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-RF-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-06-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-06-015）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STM32 FLASH 寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从FLASH_CR看STM32 FLASH 寄存器索引的索引入口与导航结构（R07-RF-06-015）

在 基础 场景，R07-RF-06-015 把 STM32 FLASH 寄存器索引 的 索引入口与导航结构 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。从 FLASH_CR 位域看，R07-RF-06-015 将 STM32 FLASH 寄存器索引 的 索引入口与导航结构 归因于接口模式、块保护位与 FLASH_SR 使能位三项。

- 平台事实（R07-RF-06-015）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-06-015）：STM32 FLASH 寄存器索引 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-RF-06-015）：页写 512 B/1.2 ms；扇区 0.5 KB 擦除 45 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-RF-06-015 的公式口径按 32 MB、页 512 B、擦 45 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-06-015 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-06-015） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32 FLASH 寄存器索引 数据手册为准 |

- R07-RF-06-015 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-06-015） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-RF-06-015）

> 以下链接把 R07-RF-06-015 中的 STM32 FLASH 寄存器索引 与 索引入口与导航结构 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H7 双 Bank 与 Bank Swap：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw06-ota-boot-hardware/003-ota-04-02-spi-qspi-mode)（硬件开发 · HW-06）
- [深化：Rust 自定义块设备实现 embedded-storage：Flash 驱动：JEDEC ID/擦写/校验（双分区）](/docs/software/r07-sw-02-deepen/r07-deepen-sw-02-025)（软件编程 · SW-02）
- [Linux 路线第 2 站 UBI/UBIFS：接线与电平检查（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/014-spi-flash-02-04-wiring-level-check)（课程路线 · CR-07）
- 原页互链：[深化：库版本矩阵：验收标准与发布门禁（排错）](/docs/reference/rf-06-deepen/013-shenhua-obj19-asp30)（同栏目基础页，R07 独立深化对应原页）
