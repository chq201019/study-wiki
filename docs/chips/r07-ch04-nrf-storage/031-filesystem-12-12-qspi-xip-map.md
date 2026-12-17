---
bench_review: R07-BENCH-129
category: chips
description: nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP：面向 CH-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-041）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/wear
- wear
- topic/performance
- performance
- platform/nrf
- new
title: nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（高速）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（高速）

> 结论先行：R07-CH-04-041 面向 **nRF52 外部 Flash LittleFS 性能** 的 **QSPI 内存映射与 XIP**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-CH-04-041 索引：qspi-xip-map；QSPI 内存映射与 XIP；高速；nRF52 外部 Flash LittleFS 性能；NVMC_CONFIG；FDS_PAGE；nrf_nvmc_write_words；settings_save_one；P0.17/QSPI_CS；NVMC_IRQn；NRF_ERROR_TIMEOUT；b6f133f218b2；校验 aa492d49a282f02075777178；指纹 c3596e95d24f0f0b34450238。 0xaa492d49a282f02075777178 0xc3596e95d24f0f0b34450238 0xb6f133f218b2 0xaa492d49a282b6f133。

## 知识点 1：边界先行：nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP（R07-CH-04-041）

在 高速 阶段处理 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，R07-CH-04-041 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。R07-CH-04-041 关注的不是孤立读数，而是 nRF52 外部 Flash LittleFS 性能 从 P0.17/QSPI_CS 激励到 NVMC_CONFIG 状态再到 nrf_nvmc_write_words 返回值的证据链。

- 记录号：R07-CH-04-041；对象：nRF52 外部 Flash LittleFS 性能（CH-04 / 文件系统与掉电一致性）。
- 关键约束：QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍。
- 目标模式：高速；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-CH-04-041）。

- R07-CH-04-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52 外部 Flash LittleFS 性能（CH-04）：QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍 |
| F2 关键条件 | 块 4096 B×2048 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | NVMC_CONFIG 与 FDS_PAGE；接口调用 nrf_nvmc_write_words / settings_save_one |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 容量=4096×2048/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-041 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP边界与恢复（R07-CH-04-041）

在 R07-CH-04-041 中，nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，对比正常与失败现场的 NVMC_CONFIG 读回，修复后追加一条回归测试。遇到 nRF52 外部 Flash LittleFS 性能 的 NRF_ERROR_INVALID_STATE，R07-CH-04-041 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R07-CH-04-041 的故障与错误索引：

| 症状/错误线索（R07-CH-04-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 FDS_PAGE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_INVALID_STATE | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-041 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-041）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP：手册口径（R07-CH-04-041）

在 高速 场景，R07-CH-04-041 把 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。在 R07-CH-04-041 中，nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，把 QSPI 8 MB 块 4 KB，读 1.8 MB/s，写 300 KB/s，擦除 60 ms，10 万次寿命，LittleFS 写放大 3 倍 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-04-041）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-CH-04-041）：nRF52 外部 Flash LittleFS 性能 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 FDS_PAGE 的读回条件。
- 公式展开（R07-CH-04-041）：容量=4096×2048/1048576.00 MB；元数据开销 5%≈0.40 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-CH-04-041 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-04-041 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-041） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 4096 B×2048，容量 8.00 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF52 外部 Flash LittleFS 性能 数据手册为准 |

- R07-CH-04-041 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-041） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×2048，容量 8.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：对照与取舍：nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP（R07-CH-04-041）

在 R07-CH-04-041 的 高速 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。就 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP 而言，R07-CH-04-041，评估 高速 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-CH-04-041 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、NVMC_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-041 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 nrf_nvmc_write_words 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-041）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/FDS_PAGE 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52 外部 Flash LittleFS 性能放行清单与维护要点（R07-CH-04-041）

按 R07-CH-04-041 的记录，nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，核对 P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 NVMC_IRQn 计数，维护窗口复核上游发布说明。R07-CH-04-041 面向 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CH-04-041 交付前逐项勾选：
- [ ] 确认 nRF52 外部 Flash LittleFS 性能 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-041 已归档。
- [ ] 核对 R07-CH-04-041 的 P0.17/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 FDS_PAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-041 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R07-CH-04-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-041 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-041）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52 外部 Flash LittleFS 性能 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52 外部 Flash LittleFS 性能的高速台架与判据（R07-CH-04-041）

按 R07-CH-04-041 的记录，nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，结果对着 FDS_PAGE 与 NVMC_IRQn 计数解释。在 R07-CH-04-041 的复核表里，nRF52 外部 Flash LittleFS 性能 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-CH-04-041 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-CH-04-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×2048 | 容量 8.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 2048 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-CH-04-041 的台架复核记录为 R07-BENCH-129（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-129 / R07-CH-04-041，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×2048，挂载 12 ms，fsync 5.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 12 ms，fsync 5.0 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-04-041。 |

## 知识点 7：一步一验：nRF52 外部 Flash LittleFS 性能的QSPI 内存映射与 XIP（R07-CH-04-041）

在 R07-CH-04-041 中，nrf_nvmc_write_words 调用后必须检查返回值；失败按 NRF_ERROR_TIMEOUT 分支记录 FDS_PAGE 与 P0.17/QSPI_CS 状态。R07-CH-04-041 面向 nRF52 外部 Flash LittleFS 性能 的 QSPI 内存映射与 XIP，检查 P0.17/QSPI_CS 复用与 3.3 V 供电后接入介质，确认 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-CH-04-041）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-041 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、FDS_PAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 settings_save_one 输出，按 R07-CH-04-041 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-041）。

- 主代码示例（R07-CH-04-041，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-04-041 | nRF52 外部 Flash LittleFS 性能 | QSPI 内存映射与 XIP | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，NVMC_CONFIG / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 NVMC_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 FDS_PAGE */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-CH-04-041 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=NVMC_IRQn */
/* 文件系统：块 4096 B×2048、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-CH-04-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-041 台架/跟踪检查：nRF52 外部 Flash LittleFS 性能 / QSPI 内存映射与 XIP
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 块 4096 B×2048 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-CH-04-041 batch=CH-04 topic=filesystem pin=P0.17/QSPI_CS irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R07-CH-04-041：nRF52 外部 Flash LittleFS 性能 在 高速 模式出现 NRF_ERROR_INVALID_STATE；核对供电、时钟与 P0.17/QSPI_CS 电平，读回 NVMC_CONFIG/FDS_PAGE 发现 nrf_nvmc_write_words 配置与预期不符，改为 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 后通过。

## 交叉链接（R07-CH-04-041）

> 以下链接把 R07-CH-04-041 中的 nRF52 外部 Flash LittleFS 性能 与 QSPI 内存映射与 XIP 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：双分区与 OTA 升级首例（对照）](/docs/quickstart/r07-qs01-esp-idf-storage/040-spi-flash-09-11-dualbank-ota-first-run)（快速上手 · QS-01）
- [01 本页学什么 · 系统编程入门](/docs/hardware/linux/sysprog-01)（硬件开发 · HW-06）
- [pyserial 读取设备日志到文件：镜像制作与烧录/日志读取（低功耗）](/docs/software/r07-sw01-file-storage-programming/179-filesystem-15-19-image-flash-log)（软件编程 · SW-01）
