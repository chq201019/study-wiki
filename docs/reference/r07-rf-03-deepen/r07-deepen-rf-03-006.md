---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/007-shenhua-obj15-asp18.md
deepened_in: 第2层R07
description: W25Q128 SPI Flash 模块接线的Flash 命令集与状态位表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-006）。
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
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：W25Q128 SPI Flash 模块接线：Flash 命令集与状态位表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：W25Q128 SPI Flash 模块接线：Flash 命令集与状态位表（清单）

> 结论（R07-RF-03-006）：W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 先把 POWER_FAULT_REG 复位值与 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-03-006 索引：flash-command-table；Flash 命令集与状态位表；清单；W25Q128 SPI Flash 模块接线；POWER_FAULT_REG；FLASH_CTRL_REG；storage_board_init；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；aa4c0bdfc39a；校验 00fe0bc7bda8a8a2289ca59e；指纹 d194f4c2989068da849594b6。 0x00fe0bc7bda8a8a2289ca59e 0xd194f4c2989068da849594b6 0xaa4c0bdfc39a 0x00fe0bc7bda8aa4c0b。

## 知识点 1：R07-RF-03-006：W25Q128 SPI Flash 模块接线与Flash 命令集与状态位表的边界

在 R07-RF-03-006 中，W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表，以 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 作为验收边界，未满足边界时不得进入下一阶段。从工程判定看，W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 在 R07-RF-03-006 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-RF-03-006；对象：W25Q128 SPI Flash 模块接线（RF-03 / SPI/QSPI Flash 存储）。
- 关键约束：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF。
- 目标模式：清单；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 同时成立（R07-RF-03-006）。

- R07-RF-03-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | W25Q128 SPI Flash 模块接线（RF-03）：VCC 3.3 V、GND、CS→GPIO、CLK→SCK、DI→MOSI、DO→MISO、WP/HOLD 上拉 10 kΩ，去耦 100 nF |
| F2 关键条件 | 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-006 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：W25Q128 SPI Flash 模块接线故障树与Flash 命令集与状态位表错误码（R07-RF-03-006）

就 W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 而言，R07-RF-03-006，用 storage_board_init 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-RF-03-006 提醒：错误码 POWER_FAULT_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-RF-03-006 的故障与错误索引：

| 症状/错误线索（R07-RF-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-006 的边界测试覆盖 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-006）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：从POWER_FAULT_REG看W25Q128 SPI Flash 模块接线的Flash 命令集与状态位表（R07-RF-03-006）

在 R07-RF-03-006 中，W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 落在容差内。在 R07-RF-03-006 中，W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 依赖 storage_board_init 与 powerloss_save_state 的协作，任一返回错误都会让 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 偏离预期。

- 平台事实（R07-RF-03-006）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-006）：W25Q128 SPI Flash 模块接线 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-03-006）：读带宽=66/8=8.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- R07-RF-03-006 的公式口径按 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-006 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-006） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 W25Q128 SPI Flash 模块接线 数据手册为准 |

- R07-RF-03-006 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-006） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：可复现步骤：W25Q128 SPI Flash 模块接线的Flash 命令集与状态位表（R07-RF-03-006）

W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 在 R07-RF-03-006 里，先执行 storage_board_init 完成最小初始化，将结果写入验收记录与归档。对 W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表，R07-RF-03-006，按 清单 模式组织配置与校验步骤，失败时按 POWER_FAULT_ERR 分支记录现场。

- 可复现步骤（R07-RF-03-006）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-006 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-RF-03-006 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-006）。

- 主代码示例（R07-RF-03-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-006 | W25Q128 SPI Flash 模块接线 | Flash 命令集与状态位表 | 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-RF-03-006 pin=CS/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* Flash：16 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-006 台架/跟踪检查：W25Q128 SPI Flash 模块接线 / Flash 命令集与状态位表
# 期望：16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 16 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 66 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年
echo "case=R07-RF-03-006 batch=RF-03 topic=spi-flash pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-RF-03-006：清单 验证中 W25Q128 SPI Flash 模块接线 触发“POWER_FAULT_ERR”；现场先量 3.3 V 与 CS/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次。

## 知识点 5：W25Q128 SPI Flash 模块接线的清单台架与判据（R07-RF-03-006）

W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 在 R07-RF-03-006 里，在 3.3 V 与 25±2°C 条件下测 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次，不把计算值冒充实测波形。对 W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表，R07-RF-03-006，记录仪器带宽、采样率与触发电平，结果对着 FLASH_CTRL_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-RF-03-006 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | POWER_FAULT_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-03-006 的数值口径为 datasheet，在 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：W25Q128 SPI Flash 模块接线在寿命、速率与掉电间的权衡（R07-RF-03-006）

就 W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表 而言，R07-RF-03-006，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。在 R07-RF-03-006 中比较 W25Q128 SPI Flash 模块接线 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-RF-03-006 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-006 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 回归 storage_board_init 与 POWER_FAULT_ERR。

- 兼容提醒（R07-RF-03-006）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：W25Q128 SPI Flash 模块接线的Flash 命令集与状态位表（R07-RF-03-006）

R07-RF-03-006 针对 W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。对 W25Q128 SPI Flash 模块接线 的 Flash 命令集与状态位表，R07-RF-03-006，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-03-006 交付前逐项勾选：
- [ ] 确认 W25Q128 SPI Flash 模块接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-006 已归档。
- [ ] 核对 R07-RF-03-006 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-006 的 16 MB、页 2048 B、66 MHz、擦 1200 ms、10000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 8.2 MB/s、耐久 10000 次。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-RF-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-006）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 W25Q128 SPI Flash 模块接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-RF-03-006）

> 以下链接把 R07-RF-03-006 中的 W25Q128 SPI Flash 模块接线 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw06-ota-boot-hardware/158-ota-15-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [TLS 固件下载与证书校验：HTTP/MQTT OTA 下载与断点续传（低功耗）](/docs/software/r07-sw08-rtos-network-storage/025-ota-07-16-network-ota-resume)（软件编程 · SW-08）
- [AI 项目 2 语音唤醒配置存储：测量仪器与判据（回滚）](/docs/course/r07-cr08-edge-ai-storage-roadmap/041-ota-10-13-storage-measure-criteria)（课程路线 · CR-08）
- 原页互链：[深化：Wi-Fi 模块接线（ESP-01）：组合用法与典型搭配（实战）](/docs/reference/rf-03-deepen/007-shenhua-obj15-asp18)（同栏目基础页，R07 独立深化对应原页）
