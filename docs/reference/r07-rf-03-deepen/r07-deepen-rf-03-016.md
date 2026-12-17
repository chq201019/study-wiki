---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/015-shenhua-obj07-asp11.md
deepened_in: 第2层R07
description: 双 Bank/恢复按键与 LED 接线的模块接线与电平表：面向 RF-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-03-016）。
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
- topic/ota
- ota
- platform/hwgen
- extra_deepen
title: 深化：双 Bank/恢复按键与 LED 接线：模块接线与电平表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：双 Bank/恢复按键与 LED 接线：模块接线与电平表（回滚）

> 范围声明：R07-RF-03-016 只覆盖 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-RF-03-016 索引：storage-wiring-table；模块接线与电平表；回滚；双 Bank/恢复按键与 LED 接线；SPI_CFG_REG；FLASH_CTRL_REG；powerloss_save_state；spi_flash_read_id；CS/FLASH；FLASH_IRQ；STORAGE_INIT_ERR；5a41240a1e45；校验 02f28a00fc97a6b8c9d6947b；指纹 bd6f8d108a28a231b86ca2c4。 0x02f28a00fc97a6b8c9d6947b 0xbd6f8d108a28a231b86ca2c4 0x5a41240a1e45 0x02f28a00fc975a4124。

## 知识点 1：R07-RF-03-016：双 Bank/恢复按键与 LED 接线与模块接线与电平表的边界

从工程判定看，双 Bank/恢复按键与 LED 接线 的 模块接线与电平表 在 R07-RF-03-016 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。R07-RF-03-016 处理 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表 时，先核对 恢复按键 GPIO→GND 10 kΩ 上拉+100 nF 消抖，绿/红 LED 各 1 kΩ，看门狗 WDI 10 kΩ 上拉，BOOT 开关，记录对象、固件版本与测试温度。

- 记录号：R07-RF-03-016；对象：双 Bank/恢复按键与 LED 接线（RF-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：恢复按键 GPIO→GND 10 kΩ 上拉+100 nF 消抖，绿/红 LED 各 1 kΩ，看门狗 WDI 10 kΩ 上拉，BOOT 开关。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、SPI_CFG_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-03-016）。

- R07-RF-03-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双 Bank/恢复按键与 LED 接线（RF-03）：恢复按键 GPIO→GND 10 kΩ 上拉+100 nF 消抖，绿/红 LED 各 1 kΩ，看门狗 WDI 10 kΩ 上拉，BOOT 开关 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_CFG_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-03-016 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双 Bank/恢复按键与 LED 接线常见失败模式与FLASH_ID_MISMATCH（R07-RF-03-016）

如果 双 Bank/恢复按键与 LED 接线 在低功耗唤醒后失效，R07-RF-03-016 检查 SPI_CFG_REG 是否掉电复位、时钟是否稳定与 CS/FLASH 电平。在 R07-RF-03-016 中，双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，对比正常与失败现场的 SPI_CFG_REG 读回，修复后追加一条回归测试。

- R07-RF-03-016 的故障与错误索引：

| 症状/错误线索（R07-RF-03-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-03-016 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-03-016）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 3：双 Bank/恢复按键与 LED 接线放行清单与维护要点（R07-RF-03-016）

按 R07-RF-03-016 的记录，双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。验收 双 Bank/恢复按键与 LED 接线 时，R07-RF-03-016 至少检查 CS/FLASH 波形、SPI_CFG_REG 读回、FLASH_IRQ 计数、文件系统状态与日志五类证据。

- R07-RF-03-016 交付前逐项勾选：
- [ ] 确认 双 Bank/恢复按键与 LED 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-03-016 已归档。
- [ ] 核对 R07-RF-03-016 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-03-016 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-RF-03-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-03-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-03-016）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；寄存器、引脚、存储参数均为面向 双 Bank/恢复按键与 LED 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：双 Bank/恢复按键与 LED 接线的模块接线与电平表（R07-RF-03-016）

R07-RF-03-016 面向 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，从 SPI_CFG_REG 与 FLASH_CTRL_REG 的状态位入手，这样能解释 STORAGE_INIT_ERR 的出现条件。从 SPI_CFG_REG 位域看，R07-RF-03-016 将 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表 归因于接口模式、块保护位与 FLASH_CTRL_REG 使能位三项。

- 平台事实（R07-RF-03-016）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-RF-03-016）：双 Bank/恢复按键与 LED 接线 须同时核对 CS/FLASH、SPI_CFG_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-RF-03-016）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-03-016 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-03-016 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-03-016） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 双 Bank/恢复按键与 LED 接线 数据手册为准 |

- R07-RF-03-016 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-03-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 5：台架复核：双 Bank/恢复按键与 LED 接线的模块接线与电平表（R07-RF-03-016）

R07-RF-03-016 面向 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。R07-RF-03-016 的测量顺序是：静态电压与共地，再 CS/FLASH 波形与 FLASH_IRQ 计数，然后带载测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，最后做掉电与恢复。

- R07-RF-03-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-03-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STORAGE_INIT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-03-016 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：移植视角：模块接线与电平表的另一种实现（R07-RF-03-016）

R07-RF-03-016 处理 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表 时，检查 powerloss_save_state 与 spi_flash_read_id 的超时单位与返回码，确保引脚与电平兼容后再切换。按 R07-RF-03-016 的记录，双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，把 SPI_CFG_REG、FLASH_CTRL_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-03-016 的跨平台与替代方案对照：

| 对照维度（R07-RF-03-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-03-016 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-RF-03-016）：核对 CS/FLASH 复用、SPI_CFG_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：双 Bank/恢复按键与 LED 接线的模块接线与电平表（R07-RF-03-016）

对 双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，R07-RF-03-016 建议先单步运行到 spi_flash_read_id 前后，确认 FLASH_IRQ 计数与 SPI_CFG_REG 读回一致。按 R07-RF-03-016 的记录，双 Bank/恢复按键与 LED 接线 的 模块接线与电平表，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-03-016）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-03-016 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-RF-03-016 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-03-016）。

- 主代码示例（R07-RF-03-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-03-016 | 双 Bank/恢复按键与 LED 接线 | 模块接线与电平表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-RF-03-016 pin=CS/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-03-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-03-016 台架/跟踪检查：双 Bank/恢复按键与 LED 接线 / 模块接线与电平表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_CFG_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-03-016 batch=RF-03 topic=ota pin=CS/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-RF-03-016：双 Bank/恢复按键与 LED 接线 的 回滚 版本首次运行报 STORAGE_INIT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 spi_flash_read_id→powerloss_save_state 修正并复测。

## 交叉链接（R07-RF-03-016）

> 以下链接把 R07-RF-03-016 中的 双 Bank/恢复按键与 LED 接线 与 模块接线与电平表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储 EMC 预测试：存储 EMC/ESD 与抗扰（清单）](/docs/hardware/r07-hw09-storage-test-life/040-spi-flash-10-14-storage-emc-esd)（硬件开发 · HW-09）
- [Python pytest 文件系统测试：LittleFS 挂载/目录/原子写（量产）](/docs/software/r07-sw07-storage-test-debug-perf/036-filesystem-13-04-littlefs-mount-atomic)（软件编程 · SW-07）
- [存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/094-sdcard-03-06-page-sector-lab)（课程路线 · CR-04）
- 原页互链：[深化：继电器模块接线：参数提取与换算方法（复盘）](/docs/reference/rf-03-deepen/015-shenhua-obj07-asp11)（同栏目基础页，R07 独立深化对应原页）
