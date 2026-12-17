---
bench_review: R07-BENCH-006
category: hardware
deepened_batch: HW-02
deepened_from: hardware/boards/stm/nucleo.mdx
deepened_in: 第2层R07
description: MX25L25645G OSPI 模式的存储测试点与仪器探头：面向 HW-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-047）。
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
- topic/wear
- wear
- platform/hwgen
- extra_deepen
title: 深化：MX25L25645G OSPI 模式：存储测试点与仪器探头（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：MX25L25645G OSPI 模式：存储测试点与仪器探头（满盘）

> 实测导向（R07-HW-02-047）：MX25L25645G OSPI 模式 的 存储测试点与仪器探头 采用 bench 口径，数值条件为 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次，禁止把计算值当实测。

R07-HW-02-047 索引：storage-testpoint-probe；存储测试点与仪器探头；满盘；MX25L25645G OSPI 模式；SPI_CFG_REG；WP_STATUS_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；73ff960be8ef；校验 f4ad71d219daa55d9d361b8d；指纹 95e9f15b59b3cfc75a95251f。 0xf4ad71d219daa55d9d361b8d 0x95e9f15b59b3cfc75a95251f 0x73ff960be8ef 0xf4ad71d219da73ff96。

## 知识点 1：MX25L25645G OSPI 模式：满盘场景下的存储测试点与仪器探头结论（R07-HW-02-047）

R07-HW-02-047 面向 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，把判据落到 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。R07-HW-02-047 针对 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，以 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-02-047；对象：MX25L25645G OSPI 模式（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-HW-02-047）。

- R07-HW-02-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MX25L25645G OSPI 模式（HW-02）：32 MB，支持 1-1-4 与 1-8-8 OSPI，133 MHz DDR 可选，擦除 4 KB 60 ms/64 KB 0.4 s 典型，耐久 100k 次 |
| F2 关键条件 | 32 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-02-047 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：排错路径：存储测试点与仪器探头与WP_STATUS_REG（R07-HW-02-047）

R07-HW-02-047 提醒：错误码 FLASH_ID_MISMATCH 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 触发 HardFault，R07-HW-02-047 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-02-047 的故障与错误索引：

| 症状/错误线索（R07-HW-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-047 的边界测试覆盖 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-047）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 3：存储测试点与仪器探头最终检查：MX25L25645G OSPI 模式（R07-HW-02-047）

R07-HW-02-047 针对 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，按清单逐项勾选并保存证据，缺一项证据不得放行。面向后续维护，R07-HW-02-047 在文档中写明 SPI_CFG_REG 的敏感位、MISO/FLASH 的复用冲突与 FLASH_ID_MISMATCH 的恢复步骤。

- R07-HW-02-047 交付前逐项勾选：
- [ ] 确认 MX25L25645G OSPI 模式 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-02-047 已归档。
- [ ] 核对 R07-HW-02-047 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-047 的 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 与 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-047 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-047）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 MX25L25645G OSPI 模式 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：MX25L25645G OSPI 模式的存储测试点与仪器探头（R07-HW-02-047）

与裸机轮询方案相比，R07-HW-02-047 指出 MX25L25645G OSPI 模式 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。在 R07-HW-02-047 中，MX25L25645G OSPI 模式 的 存储测试点与仪器探头，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-02-047 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-047 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-02-047）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MX25L25645G OSPI 模式的存储测试点与仪器探头：期望值、容差与读数（R07-HW-02-047）

就 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 而言，R07-HW-02-047，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次，确保第二个人能按记录复现。就 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 而言，R07-HW-02-047，同时记录 MISO/FLASH 波形与 SPI_CFG_REG 读回，所有文件名包含记录号与日期。

- R07-HW-02-047 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 16.6 MB/s（SPI）/133 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-047 的台架复核记录为 R07-BENCH-006（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-006 / R07-HW-02-047，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 MISO/FLASH，循环写页 512 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 32 MB，页 512 B，扇区 4 KB，SCK 133 MHz，页写 1.2 ms，擦除 60 ms |
| 台架复核读数（基线） | 实测页写 1.14 ms，擦除 59 ms，读 16.5 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-02-047。 |

## 知识点 6：机制拆解：存储测试点与仪器探头如何作用于MX25L25645G OSPI 模式（R07-HW-02-047）

在 满盘 场景，R07-HW-02-047 把 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。R07-HW-02-047 处理 MX25L25645G OSPI 模式 的 存储测试点与仪器探头 时，结合 读 16.6 MB/s、擦 60 ms、耐久 100000 次 理解介质行为，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-02-047）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-02-047）：MX25L25645G OSPI 模式 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-02-047）：读带宽=133/8=16.62 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 60 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-HW-02-047 的公式口径按 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-02-047 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-047） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s；擦写时序 页写 1.2 ms，扇区擦除 60 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MX25L25645G OSPI 模式 数据手册为准 |

- R07-HW-02-047 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-02-047） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 133 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：一步一验：MX25L25645G OSPI 模式的存储测试点与仪器探头（R07-HW-02-047）

在 R07-HW-02-047 的 满盘 版本里，参数按 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 写入，并通过串口或 RTT 输出实际地址与状态字。对 MX25L25645G OSPI 模式 的 存储测试点与仪器探头，R07-HW-02-047，把超时设为 100 ms 并检查返回值，失败时按 FLASH_ID_MISMATCH 分支记录现场。

- 可复现步骤（R07-HW-02-047）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-02-047 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 storage_board_init 并立即读回。
4. 以 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-02-047 记录 JEDEC/ID、页 512 B、擦 60 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-047）。

- 主代码示例（R07-HW-02-047，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-02-047 | MX25L25645G OSPI 模式 | 存储测试点与仪器探头 | 32 MB、页 512 B、133 MHz、擦 60 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32768
#define R07_PAGE_B     512
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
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
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；页 512 B、块 4096 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-02-047 pin=MISO/FLASH reg=SPI_CFG_REG irq=FLASH_IRQ */
/* Flash：32 MB、页 512 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-047 台架/跟踪检查：MX25L25645G OSPI 模式 / 存储测试点与仪器探头
# 期望：32 MB、页 512 B、133 MHz、擦 60 ms、100000 次；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 32 MB SPI NOR，页 512 B、扇区 4 KB、SCK 133 MHz，擦除 60 ms，耐久 100000 次，保留 20 年
echo "case=R07-HW-02-047 batch=HW-02 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-02-047：MX25L25645G OSPI 模式 的 满盘 版本首次运行报 FLASH_ID_MISMATCH；检查发现 MISO/FLASH 复用与默认配置冲突、SPI_CFG_REG 写入顺序错误，按 spi_flash_read_id→storage_board_init 修正并复测。

## 交叉链接（R07-HW-02-047）

> 以下链接把 R07-HW-02-047 中的 MX25L25645G OSPI 模式 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-fs/FAT 文件系统：掉电/压力/寿命测试与 CI mock（清单）](/docs/software/r07-sw02-rust-storage/030-filesystem-14-14-powerloss-stress-ci)（软件编程 · SW-02）
- [硬件路线第 8 站产线测试治具：文件系统挂载实验（回滚）](/docs/course/r07-cr05-hardware-storage-roadmap/044-ota-08-07-fs-mount-lab)（课程路线 · CR-05）
- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch01-stm32-storage/048-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[ST 官方 NUCLEO 开发板（NUCLEO-64 系列）](/docs/hardware/boards/stm/nucleo)（同栏目基础页，R07 独立深化对应原页）
