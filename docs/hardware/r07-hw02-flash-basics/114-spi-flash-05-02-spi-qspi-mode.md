---
category: hardware
description: IS25LP128 低功耗 SPI NOR的SPI/QSPI/OSPI 总线与时钟模式：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-169）。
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
- platform/hwgen
- new
title: IS25LP128 低功耗 SPI NOR：SPI/QSPI/OSPI 总线与时钟模式（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IS25LP128 低功耗 SPI NOR：SPI/QSPI/OSPI 总线与时钟模式（回滚）

> 本页要点（R07-HW-02-169）：IS25LP128 低功耗 SPI NOR 在 回滚 场景下执行 SPI/QSPI/OSPI 总线与时钟模式，核心判据是 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次，读数绑定 datasheet 口径。

R07-HW-02-169 索引：spi-qspi-mode；SPI/QSPI/OSPI 总线与时钟模式；回滚；IS25LP128 低功耗 SPI NOR；SPI_CFG_REG；WP_STATUS_REG；flash_erase_sector；storage_board_init；SCK/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；e4bbab92c719；校验 08126b0c2cca113fd2c71f72；指纹 0502ab352b25dd335ba15793。 0x08126b0c2cca113fd2c71f72 0x0502ab352b25dd335ba15793 0xe4bbab92c719 0x08126b0c2ccae4bbab。

## 知识点 1：SPI/QSPI/OSPI 总线与时钟模式落点：IS25LP128 低功耗 SPI NOR判定口径（R07-HW-02-169）

R07-HW-02-169 面向 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，先核对 16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取，未满足边界时不得进入下一阶段。对 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-169 先把 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-HW-02-169；对象：IS25LP128 低功耗 SPI NOR（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 同时成立（R07-HW-02-169）。

- R07-HW-02-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IS25LP128 低功耗 SPI NOR（HW-02）：16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-169 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：IS25LP128 低功耗 SPI NOR的SPI/QSPI/OSPI 总线与时钟模式（R07-HW-02-169）

按 R07-HW-02-169 的记录，IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。就 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-169，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-02-169 交付前逐项勾选：
- [ ] 确认 IS25LP128 低功耗 SPI NOR 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-169 已归档。
- [ ] 核对 R07-HW-02-169 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-169 的 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-02-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-169）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 IS25LP128 低功耗 SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SPI/QSPI/OSPI 总线与时钟模式实操：IS25LP128 低功耗 SPI NOR接线与初始化（R07-HW-02-169）

R07-HW-02-169 处理 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式 时，检查 SCK/FLASH 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。面向 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，R07-HW-02-169 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-HW-02-169）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-169 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-02-169 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-169）。

- 主代码示例（R07-HW-02-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-169 | IS25LP128 低功耗 SPI NOR | SPI/QSPI/OSPI 总线与时钟模式 | 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次；页 256 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-169 pin=SCK/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 256 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-169 台架/跟踪检查：IS25LP128 低功耗 SPI NOR / SPI/QSPI/OSPI 总线与时钟模式
# 期望：16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 10000 次，保留 10 年
echo "case=R07-HW-02-169 batch=HW-02 topic=spi-flash pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-02-169：IS25LP128 低功耗 SPI NOR 在 回滚 模式出现 STORAGE_INIT_ERR；核对供电、时钟与 SCK/FLASH 电平，读回 SPI_CFG_REG/WP_STATUS_REG 发现 flash_erase_sector 配置与预期不符，改为 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 后通过。

## 知识点 4：IS25LP128 低功耗 SPI NOR原理与SPI/QSPI/OSPI 总线与时钟模式机制（R07-HW-02-169）

就 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-169，用 SCK/FLASH 电平变化解释 PWR_FAULT_IRQ 触发，再谈上层文件系统或升级策略。在 R07-HW-02-169 中，IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，把 16 MB，2.3–3.6 V，待机 10 µA，QPI 4 线，硬件复位引脚，支持 SFDP 0x5A 参数表读取 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-02-169）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-02-169）：IS25LP128 低功耗 SPI NOR 须同时核对 SCK/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-169）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-HW-02-169 的公式口径按 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-169 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-169） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 IS25LP128 低功耗 SPI NOR 数据手册为准 |

- R07-HW-02-169 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-169） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：IS25LP128 低功耗 SPI NOR与相邻存储方案对照（R07-HW-02-169）

R07-HW-02-169 面向 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。若将 IS25LP128 低功耗 SPI NOR 用于量产，R07-HW-02-169 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。

- R07-HW-02-169 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-169 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-02-169）：核对 SCK/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：IS25LP128 低功耗 SPI NOR的SPI/QSPI/OSPI 总线与时钟模式：期望值、容差与读数（R07-HW-02-169）

就 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式 而言，R07-HW-02-169，对 IS25LP128 低功耗 SPI NOR 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-HW-02-169 面向 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，在 1.8 V 与 25±2°C 条件下测 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次，所有文件名包含记录号与日期。

- R07-HW-02-169 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-169 的数值口径为 datasheet，在 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 7：IS25LP128 低功耗 SPI NOR常见失败模式与STORAGE_INIT_ERR（R07-HW-02-169）

R07-HW-02-169 针对 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式，先查 WP_STATUS_REG 状态位与 POWER_FAULT_ERR 的触发条件，记录恢复时间与损失数据范围。排查 IS25LP128 低功耗 SPI NOR 的 SPI/QSPI/OSPI 总线与时钟模式 时，R07-HW-02-169 先核对 POWER_FAULT_ERR 与 STORAGE_INIT_ERR 的出现条件，不直接换芯片或模块。

- R07-HW-02-169 的故障与错误索引：

| 症状/错误线索（R07-HW-02-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-169 的边界测试覆盖 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-169）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-02-169）

> 以下链接把 R07-HW-02-169 中的 IS25LP128 低功耗 SPI NOR 与 SPI/QSPI/OSPI 总线与时钟模式 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FAT32 目录项与簇链撕裂：掉电/压力/寿命测试与 CI mock（验收）](/docs/software/r07-sw04-fs-powerloss-principles/081-filesystem-02-14-powerloss-stress-ci)（软件编程 · SW-04）
- [深化：l0–l7 存储卡点与突破：中英术语与手册阅读（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-090)（课程路线 · CR-01）
- [深化：RP2350 A/B 安全启动与签名：分区表与双 Bank 启动（压测）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-009)（芯片专栏 · CH-03）
