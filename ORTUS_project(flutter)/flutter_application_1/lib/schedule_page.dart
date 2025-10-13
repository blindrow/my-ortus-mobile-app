import 'package:flutter/material.dart';
import 'package:table_calendar/table_calendar.dart'; 
import 'package:intl/intl.dart';


// --- ENUM И МОДЕЛИ ДАННЫХ ---

enum LessonType { regular, online, exam, changed }
enum LessonFormat { lecture, practice, lab }

class Lesson {
  final String time;
  final String title;
  final String teacher;
  final String classroom;
  final Color baseColor;
  final LessonType type; 
  final LessonFormat format; 

  const Lesson({
    required this.time,
    required this.title,
    required this.teacher,
    required this.classroom,
    required this.baseColor,
    required this.type,
    required this.format,
  });
}

class DailySchedule {
  final String day;
  final DateTime date; // ← добавлено
  final List<Lesson> lessons;

  DailySchedule({
    required this.day,
    required this.date, // ← добавлено
    required this.lessons,
  });
}



// --- СЕРВИС ДАННЫХ ---

class ScheduleService {
  static List<DailySchedule> fetchSchedule() {
    final now = DateTime.now();
    final monday = now.subtract(Duration(days: now.weekday - 1)); // текущий понедельник

    return [
      DailySchedule(
        day: 'Понедельник',
        date: monday, // ← указываем нужную дату недели
        lessons: [
          const Lesson(
            time: '08:30 - 10:00',
            title: 'Информационные системы',
            teacher: 'Иванов А.С.',
            classroom: 'Ауд. 301',
            baseColor: defaultColor,
            type: LessonType.regular,
            format: LessonFormat.lecture,
          ),
          const Lesson(
            time: '10:15 - 11:45',
            title: 'Английский язык (Онлайн)',
            teacher: 'Петрова Е.Д.',
            classroom: 'Zoom',
            baseColor: Color(0xFFD4E6F1),
            type: LessonType.online,
            format: LessonFormat.practice,
          ),
        ],
      ),
      DailySchedule(
        day: 'Вторник',
        date: DateTime(2025, 10, 6), // ← указываем нужную дату недели
        lessons: [
          const Lesson(
            time: '08:30 - 10:00',
            title: 'Экономика предприятий (Лаб)',
            teacher: 'Сидоров И.А.',
            classroom: 'Лаб. 105',
            baseColor: defaultColor,
            type: LessonType.regular,
            format: LessonFormat.lab,
          ),
        ],
      ),
      DailySchedule(
        day: 'Среда',
        date: DateTime(2025, 10, 6), // ← указываем нужную дату недели
        lessons: [
          const Lesson(
            time: '11:00 - 12:30',
            title: 'Философия',
            teacher: 'Козлова В.И.',
            classroom: 'Ауд. 410',
            baseColor: defaultColor,
            type: LessonType.regular,
            format: LessonFormat.lecture,
          ),
          const Lesson(
            time: '12:45 - 14:15',
            title: 'Математический анализ',
            teacher: 'Смирнов Г.П.',
            classroom: 'Ауд. 202',
            baseColor: defaultColor,
            type: LessonType.regular,
            format: LessonFormat.practice,
          ),
        ],
      ),
      DailySchedule(
        day: 'Четверг',
        date: DateTime(2025, 10, 6), // ← указываем нужную дату недели
        lessons: [
          const Lesson(
            time: '09:00 - 10:30',
            title: 'Сдача Долга по Физкультуре',
            teacher: 'Тренер А.В.',
            classroom: 'Спортзал',
            baseColor: Color(0xFFF9E79F), 
            type: LessonType.changed,
            format: LessonFormat.practice,
          ),
        ],
      ),
      DailySchedule(
        day: 'Пятница',
        date: DateTime(2025, 10, 6), // ← указываем нужную дату недели
        lessons: [
          const Lesson(
            time: '14:30 - 16:00',
            title: 'Экзамен по Информатике',
            teacher: 'Иванов А.С.',
            classroom: 'Ауд. 301',
            baseColor: Color(0xFFD6EAF8), 
            type: LessonType.exam,
            format: LessonFormat.lecture,
          ),
        ],
      ),
      DailySchedule(
        day: 'Суббота',
        date: DateTime(2025, 10, 6), // ← указываем нужную дату недели
        lessons: [],
      ),
      DailySchedule(
        day: 'Воскресенье',
        date: DateTime(2025, 10, 6), // ← указываем нужную дату недели
        lessons: [],
      ),
    ];
  }
}


// Цвет по умолчанию для уроков
const Color defaultColor = Color(0xFFE8F5E8);

class SchedulePage extends StatefulWidget {
  @override
  _SchedulePageState createState() => _SchedulePageState();
}

class _SchedulePageState extends State<SchedulePage> with AutomaticKeepAliveClientMixin {
  // State variables
  late DateTime _currentDate;
  late DateTime _selectedDay;
  late DateTime _focusedDay;
  late List<DailySchedule> fullSchedule;
  ScheduleViewMode _viewMode = ScheduleViewMode.week;
  final Map<DateTime, List<dynamic>> _events = {};
  final Map<DateTime, List<int>> _expandedDays = {};

  // Animation variables
  double _indicatorWidth = 0;
  double _indicatorOffset = 0;
  final GlobalKey _switcherKey = GlobalKey();
  final GlobalKey _dayKey = GlobalKey();
  final GlobalKey _weekKey = GlobalKey();
  final GlobalKey _monthKey = GlobalKey();

  // Getter for view mode
  ScheduleViewMode get _currentMode => _viewMode;
  
  // Setter for view mode
  set _currentMode(ScheduleViewMode mode) {
    if (_viewMode != mode) {
      setState(() {
        _viewMode = mode;
        _updateIndicatorPosition();
      });
    }
  }

  @override
  void initState() {
    super.initState();
    final now = DateTime.now();
    _currentDate = DateTime(now.year, now.month, now.day);
    _selectedDay = _currentDate;
    _focusedDay = _currentDate;
    fullSchedule = ScheduleService.fetchSchedule();
    
    // Initialize expanded days for the current week
    final startOfWeek = _getStartOfWeek(_currentDate);
    for (var i = 0; i < 7; i++) {
      final day = startOfWeek.add(Duration(days: i));
      _expandedDays[day] = [0, 1, 2, 3, 4, 5, 6]; // Expand all days by default
    }
    
    WidgetsBinding.instance.addPostFrameCallback((_) => _updateIndicatorPosition());
  }

  void _showDayPickerDialog() {
    showDatePicker(
      context: context,
      initialDate: _currentDate,
      firstDate: DateTime(2023, 1, 1),
      lastDate: DateTime(2030, 12, 31),
    ).then((picked) {
      if (picked != null) {
        setState(() {
          _currentDate = _normalizeDate(picked);
          _selectedDay = _normalizeDate(picked);
        });
      }
    });
  }



  void _showWeekPickerDialog() {
    final activeColor = const Color(0xFF409187);
    final todayNorm = _normalizeDate(DateTime.now());
    DateTime displayStart = _getStartOfWeek(_currentDate);

    showDialog(
      context: context,
      barrierDismissible: true,
      builder: (context) {
        return Dialog(
          backgroundColor: Colors.transparent,
          insetPadding: const EdgeInsets.symmetric(horizontal: 16),
          child: StatefulBuilder(builder: (context, setStateDialog) {
            final displayEnd = displayStart.add(const Duration(days: 6));

            Color _getTopDateColor(DateTime date) {
              return date.month == DateTime.now().month ? activeColor : Colors.grey;
            }

            return Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  // Верх: стрелки + диапазон
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      InkWell(
                        borderRadius: BorderRadius.circular(8),
                        onTap: () {
                          setStateDialog(() {
                            displayStart = displayStart.subtract(const Duration(days: 7));
                          });
                        },
                        child: const Padding(
                          padding: EdgeInsets.symmetric(horizontal: 8, vertical: 6),
                          child: Icon(Icons.arrow_back_ios, size: 18),
                        ),
                      ),

                      // Верхний диапазон с цветами по месяцу
                      Text.rich(
                        TextSpan(
                          children: [
                            TextSpan(
                              text: _formatDate(displayStart),
                              style: TextStyle(
                                fontWeight: FontWeight.bold,
                                color: _getTopDateColor(displayStart),
                              ),
                            ),
                            const TextSpan(text: ' – ', style: TextStyle(color: Colors.black87)),
                            TextSpan(
                              text: _formatDate(displayEnd),
                              style: TextStyle(
                                fontWeight: FontWeight.bold,
                                color: _getTopDateColor(displayEnd),
                              ),
                            ),
                          ],
                        ),
                      ),

                      InkWell(
                        borderRadius: BorderRadius.circular(8),
                        onTap: () {
                          setStateDialog(() {
                            displayStart = displayStart.add(const Duration(days: 7));
                          });
                        },
                        child: const Padding(
                          padding: EdgeInsets.symmetric(horizontal: 8, vertical: 6),
                          child: Icon(Icons.arrow_forward_ios, size: 18),
                        ),
                      ),
                    ],
                  ),

                  const SizedBox(height: 8),

                  // Дни недели
                  final startOfWeek = _getStartOfWeek(_currentDate);

                  Row(
                    children: List.generate(7, (index) {
                      final day = startOfWeek.add(Duration(days: index));
                      final normalizedDay = _normalizeDate(day);
                      final normalizedToday = _normalizeDate(DateTime.now());

                      final isToday = normalizedDay == normalizedToday;
                      final isSelected = _selectedDay != null && normalizedDay == _normalizeDate(_selectedDay!);

                      final dayName = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'][day.weekday - 1];
                      final dayNumber = day.day.toString();

                      Color textColor;
                      BoxDecoration decoration;

                      if (isSelected) {
                        decoration = BoxDecoration(
                          color: Colors.transparent,
                          borderRadius: BorderRadius.circular(8),
                          border: Border.all(color: Colors.grey.shade400, width: 2),
                        );
                        textColor = Colors.black87;
                      } else if (isToday) {
                        decoration = BoxDecoration(
                          color: Colors.green.withOpacity(0.2),
                          borderRadius: BorderRadius.circular(8),
                        );
                        textColor = Colors.green;
                      } else {
                        decoration = BoxDecoration(
                          color: Colors.transparent,
                          borderRadius: BorderRadius.circular(8),
                        );
                        textColor = Colors.black87;
                      }

                      return Expanded(
                        child: Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 3),
                          child: InkWell(
                            borderRadius: BorderRadius.circular(8),
                            splashColor: Colors.green.withOpacity(0.15),
                            onTap: () {
                              _showDayPickerDialog();
                            },
                            child: AnimatedContainer(
                              duration: const Duration(milliseconds: 160),
                              padding: const EdgeInsets.symmetric(vertical: 8),
                              decoration: decoration,
                              child: Column(
                                mainAxisSize: MainAxisSize.min,
                                children: [
                                  Text(
                                    dayName,
                                    style: TextStyle(
                                      fontSize: 12,
                                      fontWeight: FontWeight.w600,
                                      color: textColor,
                                    ),
                                  ),
                                  const SizedBox(height: 6),
                                  Text(
                                    dayNumber,
                                    style: TextStyle(
                                      fontSize: 16,
                                      fontWeight: FontWeight.bold,
                                      color: textColor,
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          ),
                        ),
                      );
                    }),
                  )




                ],
              ),
            );
          }),
        );
      },
    );
  }


    Widget _buildMiniWeekCalendar() {
      final startOfWeek = _getStartOfWeek(_currentDate);
      final endOfWeek = startOfWeek.add(const Duration(days: 6));
      final today = _normalizeDate(DateTime.now());

      final weekRangeText = '${_formatDate(startOfWeek)} - ${_formatDate(endOfWeek)}';

      return Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // Диапазон недели
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 6.0),
            child: Text(
              weekRangeText,
              style: const TextStyle(
                fontSize: 14,
                fontWeight: FontWeight.bold,
                color: Colors.black87,
              ),
            ),
          ),
          // Дни недели
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: List.generate(7, (index) {
              final day = startOfWeek.add(Duration(days: index));
              final isToday = day == today;
              final isSelected = _selectedDay != null && day == _selectedDay;
              final isCurrentMonth = day.month == _currentDate.month;

              final dayName = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'][day.weekday - 1];
              final dayNumber = day.day.toString();

              Color textColor = isCurrentMonth ? Colors.green : const Color(0xFF9E9E9E);
              if (isToday || isSelected) textColor = Colors.white;

              BoxDecoration decoration = BoxDecoration();
              if (isToday) {
                decoration = BoxDecoration(
                  color: Colors.green,
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: const Color(0xFF388E3C), width: 2),
                );
              } else if (isSelected) {
                decoration = BoxDecoration(
                  color: Colors.transparent,
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: Colors.green, width: 2),
                );
              }

              return Expanded(
                child: InkWell(
                  borderRadius: BorderRadius.circular(8),
                  onTap: () {
                    setState(() {
                      _selectedDay = day;
                      _currentDate = day;
                    });
                  },
                  child: Container(
                    margin: const EdgeInsets.symmetric(horizontal: 2, vertical: 4),
                    padding: const EdgeInsets.symmetric(vertical: 6),
                    decoration: decoration,
                    child: Column(
                      children: [
                        Text(
                          dayName,
                          style: TextStyle(
                            fontSize: 12,
                            fontWeight: FontWeight.bold,
                            color: textColor,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          dayNumber,
                          style: TextStyle(
                            fontSize: 14,
                            fontWeight: FontWeight.bold,
                            color: textColor,
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              );
            }),
          ),
        ],
      );
    }

 
 
  @override
  bool get wantKeepAlive => true;

  // Helper method to get schedule for a specific date
  DailySchedule _getScheduleForDate(DateTime date) {
    final normalizedDate = _normalizeDate(date);
    final weekday = date.weekday - 1; // Convert to 0-based index (0 = Monday, 6 = Sunday)
    
    if (weekday >= 0 && weekday < fullSchedule.length) {
      return fullSchedule[weekday];
    }
    
    return DailySchedule(
      day: _getWeekdayName(date.weekday),
      date: normalizedDate,
      lessons: [],
    );
  }
  
  String _getWeekdayName(int weekday) {
    switch (weekday) {
      case DateTime.monday: return 'Понедельник';
      case DateTime.tuesday: return 'Вторник';
      case DateTime.wednesday: return 'Среда';
      case DateTime.thursday: return 'Четверг';
      case DateTime.friday: return 'Пятница';
      case DateTime.saturday: return 'Суббота';
      case DateTime.sunday: return 'Воскресенье';
      default: return '';
    }
  }

  void _updateIndicatorPosition() {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final buttonKey = _getKeyForMode(_currentMode);
      final buttonRenderBox = buttonKey.currentContext?.findRenderObject() as RenderBox?;
      final switcherRenderBox = _switcherKey.currentContext?.findRenderObject() as RenderBox?;

      if (buttonRenderBox != null && switcherRenderBox != null && switcherRenderBox.hasSize) {
        setState(() {
          _indicatorWidth = buttonRenderBox.size.width - 2.5;
          final buttonGlobalPos = buttonRenderBox.localToGlobal(Offset.zero).dx;
          final switcherGlobalPos = switcherRenderBox.localToGlobal(Offset.zero).dx;
          _indicatorOffset = (buttonGlobalPos - switcherGlobalPos) - 4.0;
        });
      }
    });
  }

  GlobalKey _getKeyForMode(ScheduleViewMode mode) {
    switch (mode) {
      case ScheduleViewMode.day: return _dayKey;
      case ScheduleViewMode.week: return _weekKey;
      case ScheduleViewMode.month: return _monthKey;
    }
  }

  DateTime _normalizeDate(DateTime date) {
    return DateTime(date.year, date.month, date.day);
  }

  void _changeDay(int delta) {
    setState(() {
      _currentDate = _normalizeDate(_currentDate.add(Duration(days: delta)));
    });
  }

  void _changeWeek(int delta) {
    setState(() {
      _currentDate = _currentDate.add(Duration(days: delta * 7));
    });
  }

  String _formatDate(DateTime date) {
    final day = date.day.toString().padLeft(2, '0');
    final month = date.month.toString().padLeft(2, '0');
    final year = date.year.toString().substring(2);
    return '$day.$month.$year';
  }

  DateTime _getStartOfWeek(DateTime date) {
    int diff = date.weekday - 1; 
    return _normalizeDate(date.subtract(Duration(days: diff)));
  }
  
  bool _isDayExpanded(DateTime weekStart, int dayIndex) {
    if (!_expandedDays.containsKey(weekStart)) {
      _expandedDays[weekStart] = [];
      return false;
    }
    return _expandedDays[weekStart]!.contains(dayIndex);
  }

  void _toggleDayExpansion(DateTime weekStart, int dayIndex, bool isExpanded) {
    setState(() {
      if (!_expandedDays.containsKey(weekStart)) {
        _expandedDays[weekStart] = [];
      }
      if (isExpanded) {
        if (!_expandedDays[weekStart]!.contains(dayIndex)) {
          _expandedDays[weekStart]!.add(dayIndex);
        }
      } else {
        _expandedDays[weekStart]!.remove(dayIndex);
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    super.build(context);
    const activeColor = Color(0xFF409187);

    return Scaffold( 
      appBar: AppBar(
        title: const Text('Расписание', style: TextStyle(color: Colors.white, fontWeight: FontWeight.bold)),
        backgroundColor: activeColor,
        iconTheme: const IconThemeData(color: Colors.white),
      ),
      body: SingleChildScrollView(
        child: Padding(
          padding: const EdgeInsets.all(16.0),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              _buildModeSwitcher(activeColor),
              const SizedBox(height: 15),

            if (_currentMode == ScheduleViewMode.day)
              _buildDayNavigator(context)
            else if (_currentMode == ScheduleViewMode.week) ...[
              _buildWeekNavigator(context),
              const SizedBox(height: 12),
              _buildMiniWeekCalendar(), // ← мини-неделя вставляется здесь
            ]
            else
              _buildMonthCalendar(context),

            const SizedBox(height: 20),

            if (_currentMode == ScheduleViewMode.day)



            if (_currentMode == ScheduleViewMode.day || _currentMode == ScheduleViewMode.month)
              _buildDayScheduleList(_currentDate)
            else
              _buildWeekScheduleList(),
            ],
          ),
        ),
      ),
    );
  }

  // 🚨 ИСПРАВЛЕННЫЙ ВИДЖЕТ: Серый фон и точная анимация
  // В файле lib/schedule_page.dart замените _buildModeSwitcher на этот код:
// В файле lib/schedule_page.dart замените _buildModeSwitcher на этот код:
Widget _buildModeSwitcher(Color activeColor) {
    // Темно-серый цвет для обводки и неактивного текста
    final darkGrey = const Color(0xFF616161);

    return Container(
      key: _switcherKey,
      padding: const EdgeInsets.all(3.0),
      decoration: BoxDecoration(
        color: const Color(0xFFE0E0E0), // Серый фон
        borderRadius: BorderRadius.circular(30),
        // 🚨 ИСПРАВЛЕНО: Темно-серая обводка (толщина 2.0)
        border: Border.all(color: darkGrey, width: 2.0) 
      ),
      child: Stack(
        children: [
          // 1. АНИМИРОВАННЫЙ ФОН (Индикатор - остаётся зелёным)
          LayoutBuilder(
            builder: (context, constraints) {
              return AnimatedContainer(
                duration: const Duration(milliseconds: 300),
                curve: Curves.easeInOut,
                width: _indicatorWidth,
                height: 40,
                transform: Matrix4.translationValues(_indicatorOffset, 0, 0),
                decoration: BoxDecoration(
                  color: activeColor, // Зелёное выделение
                  borderRadius: BorderRadius.circular(30), 
                ),
              );
            },
          ),
          
          // 2. КНОПКИ (Поверх анимированного фона)
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children: [
              _buildModeButton('День', ScheduleViewMode.day, _dayKey, darkGrey),
              _buildModeButton('Неделя', ScheduleViewMode.week, _weekKey, darkGrey),
              _buildModeButton('Месяц', ScheduleViewMode.month, _monthKey, darkGrey),
            ],
          ),
        ],
      ),
    );
}


  // 🚨 ИСПРАВЛЕННЫЙ ВИДЖЕТ: Кнопка (вызывает обновление позиции)
  // В файле lib/schedule_page.dart замените _buildModeButton на этот код:
  Widget _buildModeButton(String title, ScheduleViewMode mode, GlobalKey key, Color darkGrey) {
    final isActive = _currentMode == mode;
    const activeColor = Color(0xFF409187);
    
    return Expanded(
      child: InkWell(
        borderRadius: BorderRadius.circular(30),
        onTap: () {
          setState(() {
            _currentMode = mode;
            if (mode == ScheduleViewMode.month && _selectedDay != null) {
              _currentDate = _selectedDay!;
            }
            _updateIndicatorPosition(); // ОБНОВЛЯЕМ ПОЗИЦИЮ ИНДИКАТОРА
          });
        },
        child: Container(
          key: key, 
          alignment: Alignment.center,
          padding: const EdgeInsets.symmetric(vertical: 8),
          height: 40, 
          child: Text(
            title,
            style: TextStyle(
              // 🚨 ИСПРАВЛЕНО: Текст неактивной кнопки теперь темно-серый
              color: isActive ? Colors.white : darkGrey, 
              fontWeight: FontWeight.bold,
            ),
          ),
        ),
      ),
    );
  }
  
  // ... (Остальные виджеты _buildDayNavigator, _buildWeekNavigator, и т.д. ниже)
  
  Widget _buildDayNavigator(BuildContext context) {
    final normalizedToday = _normalizeDate(DateTime.now());
    final normalizedCurrent = _currentDate;
    final isToday = normalizedCurrent.difference(normalizedToday).inDays == 0; 
    const activeColor = Color(0xFF409187);

    final dateText = _formatDate(_currentDate);

    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween,
      children: [
        // Кнопка назад
        IconButton(
          onPressed: () => _changeDay(-1),
          icon: const Icon(Icons.arrow_back_ios, size: 20),
          color: Colors.black87,
        ),

        // Центральная дата + quick jump
        InkWell(
          onTap: () {
            setState(() {
              _currentDate = DateTime.now(); // quick jump на сегодня
              _selectedDay = _currentDate;
            });
          },
          borderRadius: BorderRadius.circular(8),
          child: Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
            decoration: BoxDecoration(
              color: isToday ? activeColor.withValues(alpha: 0.15) : Colors.transparent,
              borderRadius: BorderRadius.circular(8),
              border: isToday ? Border.all(color: activeColor, width: 2) : null,
            ),
            child: Text(
              dateText,
              style: TextStyle(
                fontSize: 16,
                fontWeight: FontWeight.bold,
                color: isToday ? activeColor : Colors.black87,
              ),
            ),
          ),
        ),

        // Кнопка вперед
        IconButton(
          onPressed: () => _changeDay(1),
          icon: const Icon(Icons.arrow_forward_ios, size: 20),
          color: Colors.black87,
        ),
      ],
    );
  }




  Widget _buildWeekNavigator(BuildContext context) {
    const activeColor = Color(0xFF409187);
    final startOfWeek = _getStartOfWeek(_currentDate);
    final endOfWeek = startOfWeek.add(const Duration(days: 6));
    
    final today = _normalizeDate(DateTime.now());
    final isCurrentWeek = today.isAfter(startOfWeek.subtract(const Duration(days: 1))) && 
                          today.isBefore(endOfWeek.add(const Duration(days: 1)));

    final color = isCurrentWeek ? activeColor : const Color(0xFF757575);
    final fillColor = color.withValues(alpha: 0.15); 

    final dateRangeText = '${_formatDate(startOfWeek)} - ${_formatDate(endOfWeek)}';

    return Row(
      mainAxisAlignment: MainAxisAlignment.spaceBetween, 
      children: [
        IconButton(
          onPressed: () => _changeWeek(-1),
          icon: const Icon(Icons.arrow_back_ios, size: 20, color: Colors.black87),
        ),
        
        Container( 
            alignment: Alignment.center,
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8), 
            decoration: BoxDecoration(
              border: Border.all(color: color, width: 2), 
              borderRadius: BorderRadius.circular(20),
              color: fillColor,
            ),
            child: Text(
              dateRangeText,
              style: TextStyle(
                fontSize: 14, 
                fontWeight: FontWeight.bold, 
                color: color,
              ),
              textAlign: TextAlign.center,
            ),
        ),
        
        IconButton(
          onPressed: () => _changeWeek(1),
          icon: const Icon(Icons.arrow_forward_ios, size: 20, color: Colors.black87),
        ),
      ],
    );
  }

  bool hasLessons(DateTime day) {
    final schedule = _getScheduleForDate(day);
    return schedule.lessons.isNotEmpty;
  }

  Widget _buildMonthCalendar(BuildContext context) {
    if (fullSchedule.isEmpty) return Container();

    return Card(
      elevation: 4,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(15)),
      child: TableCalendar(
        locale: 'ru_RU', 
        firstDay: DateTime.utc(2023, 1, 1),
        lastDay: DateTime.utc(2030, 12, 31),
        focusedDay: _focusedDay,
        calendarFormat: CalendarFormat.month,
        selectedDayPredicate: (day) {
          return _selectedDay != null &&
                 _selectedDay!.year == day.year &&
                 _selectedDay!.month == day.month &&
                 _selectedDay!.day == day.day;
        },
        onDaySelected: (selectedDay, focusedDay) {
          if (_selectedDay == null ||
              _selectedDay!.year != selectedDay.year ||
              _selectedDay!.month != selectedDay.month ||
              _selectedDay!.day != selectedDay.day) {
            setState(() {
              _selectedDay = selectedDay;
              _focusedDay = focusedDay;
              _currentDate = selectedDay;
            });
          }
        },
        onPageChanged: (focusedDay) {
          _focusedDay = focusedDay;
        },
        calendarStyle: CalendarStyle(
          todayDecoration: BoxDecoration(
            color: const Color(0xFF409187).withValues(alpha: 0.5),
            shape: BoxShape.circle,
          ),
          selectedDecoration: const BoxDecoration(
            color: Color(0xFF409187), 
            shape: BoxShape.circle,
          ),
          markerDecoration: const BoxDecoration(
            color: Colors.red, 
            shape: BoxShape.circle,
          ),
        ),
        calendarBuilders: CalendarBuilders(
          markerBuilder: (context, day, events) {
            if (hasLessons(day)) {
              return Positioned(
                right: 1,
                bottom: 1,
                child: Container(
                  decoration: const BoxDecoration(
                    color: Colors.red,
                    shape: BoxShape.circle,
                  ),
                  width: 6.0,
                  height: 6.0,
                ),
              );
            }
            return null;
          },
        ),
        headerStyle: const HeaderStyle(
          formatButtonVisible: false, 
          titleCentered: true,
        ),
      ),
    );
  }

  Widget _buildDayScheduleList(DateTime date) {
    final DailySchedule daily = _getScheduleForDate(date);
    
    if (daily.lessons.isEmpty) {
      return Padding(
        padding: const EdgeInsets.symmetric(vertical: 30.0),
        child: Center(
          child: Text(
            'На этот день (${daily.day}) занятий нет! Отдыхайте. 😊',
            style: const TextStyle(fontSize: 20, color: Colors.black54),
            textAlign: TextAlign.center,
          ),
        ),
      );
    }
    
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const SizedBox(height: 10),
        ...daily.lessons.map((lesson) => LessonTile(
              time: lesson.time,
              title: lesson.title, 
              teacher: lesson.teacher,
              classroom: lesson.classroom,
              baseColor: lesson.baseColor,
              type: lesson.type, 
              format: lesson.format, 
            )).toList(),
      ],
    );
  }

  Widget _buildWeekScheduleList() {
    final today = DateTime.now();

    return Column(
      children: fullSchedule.map((dailySchedule) {
        final isToday = dailySchedule.date.year == today.year &&
                        dailySchedule.date.month == today.month &&
                        dailySchedule.date.day == today.day;

        final isSelected = _selectedDay != null &&
                          dailySchedule.date.year == _selectedDay!.year &&
                          dailySchedule.date.month == _selectedDay!.month &&
                          dailySchedule.date.day == _selectedDay!.day;

        // Цвета
        Color borderColor;
        Color fillColor;

        if (isToday) {
          borderColor = const Color(0xFF388E3C);
          fillColor = const Color(0xFF388E3C).withValues(alpha: 0.25);
        } else if (isSelected) {
          borderColor = const Color(0xFF388E3C);
          fillColor = Colors.transparent;
        } else {
          borderColor = Colors.transparent;
          fillColor = Colors.transparent;
        }

        return Container(
          margin: const EdgeInsets.symmetric(vertical: 4, horizontal: 8),
          decoration: BoxDecoration(
            border: Border.all(color: borderColor, width: 2),
            borderRadius: BorderRadius.circular(12),
            color: fillColor,
          ),
          child: ExpansionTile(
            title: Text(
              dailySchedule.day,
              style: TextStyle(
                fontWeight: FontWeight.bold,
                color: isToday || isSelected ? const Color(0xFF1B5E20) : Colors.black87,
              ),
            ),
            initiallyExpanded: true,
            children: dailySchedule.lessons.map((lesson) {
              return ListTile(
                title: Text(lesson.title),
                subtitle: Text('${lesson.time} • ${lesson.teacher} • ${lesson.classroom}'),
              );
            }).toList(),
          ),
        );
      }).toList(),
    );
  }




}

// --- ВИДЖЕТЫ-ПЛИТКИ ---

class LessonTile extends StatelessWidget {
  final String time; 
  final String title; 
  final String teacher;
  final String classroom;
  final Color baseColor;
  final LessonType type; 
  final LessonFormat format; 

  const LessonTile({
    super.key,
    required this.time,
    required this.title,
    required this.teacher,
    required this.classroom,
    required this.baseColor,
    required this.type,
    required this.format,
  });

  Map<String, dynamic> _getLessonStyle() {
    switch (type) {
      case LessonType.online:
        return {'icon': Icons.laptop_windows, 'color': const Color.fromARGB(255, 27, 79, 114)};
      case LessonType.exam:
        return {'icon': Icons.assignment, 'color': const Color.fromARGB(255, 52, 152, 219)};
      case LessonType.changed:
        return {'icon': Icons.warning_amber, 'color': const Color.fromARGB(255, 230, 126, 34)};
      case LessonType.regular:
      default:
        return {'icon': Icons.menu_book, 'color': const Color(0xFF409187)};
    }
  }

  String _getFormatText() {
    switch (format) {
      case LessonFormat.lecture: return 'LECT';
      case LessonFormat.practice: return 'PRAC';
      case LessonFormat.lab: return 'LAB';
      default: return '';
    }
  }

  @override
  Widget build(BuildContext context) {
    final style = _getLessonStyle();
    final typeColor = style['color'] as Color;
    final formatText = _getFormatText();

    return Card(
      elevation: 5, 
      color: baseColor, 
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
      margin: const EdgeInsets.only(bottom: 12), 
      child: Column(
        children: [
          // 1. ЦВЕТНОЙ ВЕРХНИЙ БАР
          Container(
            height: 40,
            padding: const EdgeInsets.symmetric(horizontal: 15),
            decoration: BoxDecoration(
              color: typeColor, 
              borderRadius: const BorderRadius.only(
                topLeft: Radius.circular(12),
                topRight: Radius.circular(12),
              ),
            ),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                // 1.1. ФОРМАТ УРОКА
                Text(
                  formatText,
                  style: const TextStyle(
                    color: Colors.white,
                    fontWeight: FontWeight.w700,
                    fontSize: 14,
                  ),
                ),

                // 1.2. ВРЕМЯ УРОКА
                Text(
                  time,
                  style: const TextStyle(
                    color: Colors.white,
                    fontWeight: FontWeight.bold,
                    fontSize: 14,
                  ),
                ),

                // 1.3. СТАТУС И КНОПКА P
                Row(
                  children: [
                    Icon(style['icon'] as IconData, color: Colors.white, size: 20),
                    const SizedBox(width: 8),
                    Container(
                      width: 28,
                      height: 28,
                      decoration: BoxDecoration(
                        color: Colors.white.withValues(alpha: 0.2),
                        borderRadius: BorderRadius.circular(6),
                        border: Border.all(color: Colors.white, width: 1)
                      ),
                      child: const Center(
                        child: Text(
                          'P', 
                          style: TextStyle(
                            color: Colors.white, 
                            fontWeight: FontWeight.bold, 
                            fontSize: 14
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),

          // 2. ИНФОРМАЦИОННЫЙ БЛОК
          Container(
            width: double.infinity,
            padding: const EdgeInsets.all(12.0),
            decoration: BoxDecoration(
              color: Colors.white, 
              borderRadius: const BorderRadius.only(
                bottomLeft: Radius.circular(12),
                bottomRight: Radius.circular(12),
              ),
              border: Border.all(color: typeColor, width: 2), 
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // НАЗВАНИЕ ПРЕДМЕТА
                Text(
                  title, 
                  style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w700)
                ),
                
                // РАЗДЕЛИТЕЛЬ
                const Divider(height: 20, thickness: 1, color: Colors.black12),
                
                // ПРЕПОДАВАТЕЛЬ
                Row(
                  children: [
                    const Icon(Icons.person_outline, size: 18, color: Colors.black54),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        teacher, 
                        style: const TextStyle(color: Colors.black87)
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 5),
                
                // АУДИТОРИЯ/АДРЕС
                Row(
                  children: [
                    const Icon(Icons.location_on_outlined, size: 18, color: Colors.black54),
                    const SizedBox(width: 8),
                    Expanded(
                      child: Text(
                        classroom, 
                        style: const TextStyle(color: Colors.black87)
                      ),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class BannerWidget extends StatelessWidget {
  final Color color;
  final IconData icon;
  final String text;

  const BannerWidget({
    super.key,
    required this.color,
    required this.icon,
    required this.text,
  });

  @override
  Widget build(BuildContext context) {
    return const SizedBox.shrink(); 
  }
}

