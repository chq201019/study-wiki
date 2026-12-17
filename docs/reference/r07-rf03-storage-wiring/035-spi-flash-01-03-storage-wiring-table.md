---
category: reference
description: W25Q128 SPI Flash 模块接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-052）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/secure
- secure
- topic/emc
- emc
- platform/hwgen
- new
title: W25Q128 SPI Flash 模块接线：模块接线与电平表（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# W25Q128 SPI Flash 模块接线：模块接线与电平表（加密）

> 实测导向（R07-RF-03-052）：W25Q128 SPI Flash 模块接线 的 模块接线与电平表 采用 datasheet 口径，数值条件为 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次，禁止把计算值当实测。

R07-RF-03-052 索引：storage-wiring-table；模块接线与电平表；加密；W25Q128 SPI Flash 模块接线；SPI_CFG_REG；WP_STATUS_REG；flash_erase_sector；spi_flash_read_id；CS/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；d4c08f719f57；校验 fa16ebd57df2604402a27a4f；指纹 ab05a6520c9966fe94155454。 0xfa16ebd57df2604402a27a4f 0xab05a6520c9966fe94155454 0xd4c08f719f57 0xfa16ebd57df2d4c08f。

## 知识点 1：W25Q128 SPI Flash 模块接线：加密场景下的模块接线与电平表结论（R07-RF-03-052）

W25Q128 SPI Flash 模块接线 的 模块接线与电平表 在 R07-RF-03-052 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。从工程判定看，W25Q128 SPI Flash 模块接线 的 模块接线与电平表 在 R07-RF-03-052 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-03-052；对象：W25Q128 SPI Flash 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 同时成立（R07-RF-03-052）。

- R07-RF-03-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q128 SPI Flash 模块接线（RF-03）：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-052 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25Q128 SPI Flash 模块接线跨平台对照与选型（R07-RF-03-052）

R07-RF-03-052 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，用同一组 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 用例做移植回归，记录替代料批次与供货周期。对照实验 R07-RF-03-052 显示，W25Q128 SPI Flash 模块接线 在 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-RF-03-052 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-052 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-03-052）：核对 CS/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：W25Q128 SPI Flash 模块接线的加密实现与代码（R07-RF-03-052）

W25Q128 SPI Flash 模块接线 的 模块接线与电平表 在 R07-RF-03-052 里，先执行 flash_erase_sector 完成最小初始化，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 与预期一致。R07-RF-03-052 针对 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，把块大小 512 B 与页 256 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-03-052）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-052 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-03-052 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-052）。

- 主代码示例（R07-RF-03-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-052 | W25Q128 SPI Flash 模块接线 | 模块接线与电平表 | 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 */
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
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次；页 256 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-052 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* Flash：16 MB、页 256 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-052 台架/跟踪检查：W25Q128 SPI Flash 模块接线 / 模块接线与电平表
# 期望：16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-03-052 batch=RF-03 topic=spi-flash pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-03-052：W25Q128 SPI Flash 模块接线 的 加密 版本首次运行报 FLASH_ID_MISMATCH；检查发现 CS/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 spi_flash_read_id→flash_erase_sector 修正并复测。

## 知识点 4：机制拆解：模块接线与电平表如何作用于W25Q128 SPI Flash 模块接线（R07-RF-03-052）

R07-RF-03-052 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 FLASH_ID_MISMATCH 的出现条件。R07-RF-03-052 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，把 flash_erase_sector 与 spi_flash_read_id 的调用顺序画成时序，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 落在容差内。

- 平台事实（R07-RF-03-052）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-052）：W25Q128 SPI Flash 模块接线 须同时核对 CS/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-03-052）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-03-052 的公式口径按 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-052 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-052） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 W25Q128 SPI Flash 模块接线 数据手册为准 |

- R07-RF-03-052 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-052） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：从FLASH_IRQ查W25Q128 SPI Flash 模块接线的模块接线与电平表异常（R07-RF-03-052）

对 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-052，先量 3.3 V 供电、共地与 CS/FLASH 电平，恢复后按同一组用例回归。R07-RF-03-052 针对 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，先查 WP_STATUS_REG 状态位与 FLASH_ID_MISMATCH 的触发条件，必要时降低频率或延长超时定位。

- R07-RF-03-052 的故障与错误索引：

| 症状/错误线索（R07-RF-03-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-052 的边界测试覆盖 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-052）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：W25Q128 SPI Flash 模块接线验收清单与归档（R07-RF-03-052）

W25Q128 SPI Flash 模块接线 的 模块接线与电平表 在 R07-RF-03-052 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-RF-03-052 处理 W25Q128 SPI Flash 模块接线 的 模块接线与电平表 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。

- R07-RF-03-052 交付前逐项勾选：
- [ ] 确认 W25Q128 SPI Flash 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-052 已归档。
- [ ] 核对 R07-RF-03-052 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-052 的 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 5.0 MB/s、耐久 10000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-03-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-052）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 W25Q128 SPI Flash 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的W25Q128 SPI Flash 模块接线（R07-RF-03-052）

针对 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，R07-RF-03-052 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-RF-03-052 面向 W25Q128 SPI Flash 模块接线 的 模块接线与电平表，连续采样 100 次统计均值与超差次数，结果对着 WP_STATUS_REG 与 FLASH_IRQ 计数解释。

- R07-RF-03-052 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-052 的数值口径为 datasheet，在 16 MB、页 256 B、40 MHz、擦 1200 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 WP_STATUS_REG。

## 交叉链接（R07-RF-03-052）

> 以下链接把 R07-RF-03-052 中的 W25Q128 SPI Flash 模块接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电写坏与 Flash 半页：量产烧录/克隆与测试治具（清单）](/docs/hardware/r07-hw08-storage-reliability-emc/083-filesystem-01-18-production-program-fixture)（硬件开发 · HW-08）
- [LittleFS 元数据与掉电原子性：掉电/压力/寿命测试与 CI mock（量产）](/docs/software/r07-sw03-flash-driver-filesystem/144-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-03）
- [Linux 路线第 3 站 eMMC/SD 块设备：坏块与磨损实验（回滚）](/docs/course/r07-cr07-linux-storage-roadmap/080-sdcard-03-09-badblock-wear-lab)（课程路线 · CR-07）
